import 'dart:convert';
import 'dart:io';

enum HealthState { unconfigured, loading, ready, unavailable, offline, error }

typedef ReadHealth = Future<HealthState> Function();

class HealthClient {
  const HealthClient(this.origin, {this.timeout = const Duration(seconds: 4)});

  final Uri origin;
  final Duration timeout;

  Future<HealthState> read() async {
    if (!origin.hasAuthority ||
        origin.host.isEmpty ||
        origin.userInfo.isNotEmpty ||
        origin.hasQuery ||
        origin.hasFragment ||
        (origin.path.isNotEmpty && origin.path != '/') ||
        !_safeScheme) {
      return HealthState.unconfigured;
    }

    final client = HttpClient()..connectionTimeout = timeout;
    try {
      return await _request(client).timeout(timeout);
    } on SocketException {
      return HealthState.offline;
    } on Exception {
      return HealthState.error;
    } finally {
      client.close(force: true);
    }
  }

  bool get _safeScheme =>
      origin.scheme == 'https' ||
      (origin.scheme == 'http' &&
          {'127.0.0.1', 'localhost', '::1'}.contains(origin.host));

  Future<HealthState> _request(HttpClient client) async {
    final uri = origin.replace(path: '/actuator/health/readiness');
    final request = await client.getUrl(uri);
    request.followRedirects = false;
    request.headers.set(HttpHeaders.acceptHeader, 'application/json');
    final response = await request.close();
    if (response.statusCode != 200 && response.statusCode != 503) {
      return HealthState.error;
    }
    final bytes = <int>[];
    await for (final chunk in response) {
      if (bytes.length + chunk.length > 1024) return HealthState.error;
      bytes.addAll(chunk);
    }
    final payload = jsonDecode(utf8.decode(bytes));
    if (payload is! Map<String, dynamic>) return HealthState.error;
    final status = payload['status'];
    if (response.statusCode == 200 && status == 'UP') return HealthState.ready;
    if (response.statusCode == 503 &&
        (status == 'DOWN' || status == 'OUT_OF_SERVICE')) {
      return HealthState.unavailable;
    }
    return HealthState.error;
  }
}
