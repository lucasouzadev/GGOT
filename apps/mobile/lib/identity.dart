import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:flutter_appauth/flutter_appauth.dart';
import 'package:flutter_secure_storage/flutter_secure_storage.dart';
import 'package:material_ui/material_ui.dart';

typedef IdentityAttempt = Future<String?> Function();
typedef ReadIdentityProfile = Future<String?> Function(String token);

abstract interface class IdentityVault {
  Future<String?> read();
  Future<void> write(String value);
  Future<void> clear();
}

class _KeychainVault implements IdentityVault {
  const _KeychainVault(this.key);

  final String key;
  static const _storage = FlutterSecureStorage(
    iOptions: IOSOptions(accessibility: KeychainAccessibility.unlocked_this_device),
  );

  @override
  Future<String?> read() => _storage.read(key: key);

  @override
  Future<void> write(String value) => _storage.write(key: key, value: value);

  @override
  Future<void> clear() => _storage.delete(key: key);
}

class IdentitySession {
  IdentitySession({
    required this.authorize,
    required this.readProfile,
    required this.vault,
  });

  final IdentityAttempt authorize;
  final ReadIdentityProfile readProfile;
  final IdentityVault vault;
  Future<String?>? _pending;

  static IdentitySession? fromConfiguration({
    required String issuer,
    required String clientId,
    required String apiOrigin,
  }) {
    final provider = _httpsUri(issuer);
    final api = _httpsUri(apiOrigin);
    if (provider == null ||
        api == null ||
        (api.path.isNotEmpty && api.path != '/') ||
        clientId.trim().isEmpty ||
        clientId != clientId.trim()) {
      return null;
    }
    return IdentitySession(
      authorize: () async {
        const auth = FlutterAppAuth();
        try {
          final response = await auth.authorizeAndExchangeCode(
            AuthorizationTokenRequest(
              clientId,
              'club.ggot.app://oauth/callback',
              issuer: issuer,
              scopes: const ['openid'],
            ),
          );
          return response.accessToken;
        } on FlutterAppAuthUserCancelledException {
          return null;
        }
      },
      readProfile: (token) => _getProfile(api, token),
      vault: _KeychainVault(jsonEncode([issuer, clientId, api.origin])),
    );
  }

  static Uri? _httpsUri(String raw) {
    final uri = Uri.tryParse(raw);
    if (uri == null ||
        uri.scheme != 'https' ||
        uri.host.isEmpty ||
        uri.userInfo.isNotEmpty ||
        uri.hasQuery ||
        uri.hasFragment) {
      return null;
    }
    return uri;
  }

  Future<String?> restore() async {
    final pending = _pending;
    if (pending != null) return pending;
    final token = await vault.read();
    if (token == null) return null;
    final profile = await readProfile(token);
    if (profile == null) await vault.clear();
    return profile;
  }

  Future<String?> signIn() {
    final pending = _pending;
    if (pending != null) return pending;
    final operation = _signIn().whenComplete(() {
      _pending = null;
    });
    _pending = operation;
    return operation;
  }

  Future<String?> _signIn() async {
    final token = await authorize();
    if (token == null || token.isEmpty) return null;
    final profile = await readProfile(token);
    if (profile == null) {
      await vault.clear();
      return null;
    }
    await vault.write(token);
    return profile;
  }

  static Future<String?> _getProfile(Uri origin, String token) async {
    const timeout = Duration(seconds: 8);
    final client = HttpClient()..connectionTimeout = timeout;
    try {
      return await _requestProfile(client, origin, token).timeout(timeout);
    } finally {
      client.close(force: true);
    }
  }

  static Future<String?> _requestProfile(HttpClient client, Uri origin, String token) async {
    final request = await client.getUrl(origin.replace(path: '/api/v1/me'));
    request.followRedirects = false;
    request.headers.set(HttpHeaders.authorizationHeader, 'Bearer $token');
    request.headers.set(HttpHeaders.acceptHeader, 'application/json');
    final response = await request.close();
    if (response.statusCode == HttpStatus.unauthorized) return null;
    if (response.statusCode != HttpStatus.ok) {
      throw const FormatException('Unexpected account response');
    }

    final body = <int>[];
    await for (final chunk in response) {
      if (body.length + chunk.length > 8192) {
        throw const FormatException('Account response too large');
      }
      body.addAll(chunk);
    }
    return switch (jsonDecode(utf8.decode(body))) {
      {'displayName': final String name} when name.trim().isNotEmpty => name,
      _ => throw const FormatException('Invalid account profile'),
    };
  }
}

class IdentityPanel extends StatefulWidget {
  const IdentityPanel({super.key, required this.session});

  final IdentitySession session;

  @override
  State<IdentityPanel> createState() => _IdentityPanelState();
}

class _IdentityPanelState extends State<IdentityPanel> {
  bool _working = true;
  bool _failed = false;
  String? _name;

  @override
  void initState() {
    super.initState();
    unawaited(_run(widget.session.restore));
  }

  Future<void> _run(Future<String?> Function() action) async {
    try {
      final name = await action();
      if (!mounted) return;
      setState(() {
        _name = name;
        _failed = false;
        _working = false;
      });
    } on Exception {
      if (!mounted) return;
      setState(() {
        _failed = true;
        _working = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        if (_working)
          Semantics(liveRegion: true, child: const Text('Verificando sessão…'))
        else if (_failed)
          Semantics(liveRegion: true, child: const Text('Não foi possível abrir sua conta.'))
        else if (_name case final name?)
          Semantics(liveRegion: true, child: Text(name)),
        if (!_working && _name == null)
          TextButton(
            onPressed: () {
              setState(() {
                _working = true;
                _failed = false;
              });
              unawaited(_run(widget.session.signIn));
            },
            child: const Text('Entrar'),
          ),
      ],
    );
  }
}
