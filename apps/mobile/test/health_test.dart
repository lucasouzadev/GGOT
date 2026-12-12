import 'dart:async';
import 'dart:io';
import 'package:flutter_test/flutter_test.dart';
import 'package:ggot_mobile/health.dart';

void main() {
  test('only readiness is called, and 200 UP and 503 DOWN are distinct', () async {
    final server = await HttpServer.bind(InternetAddress.loopbackIPv4, 0);
    addTearDown(() => server.close(force: true));
    final paths = <String>[];
    var status = 200;
    server.listen((request) {
      paths.add(request.uri.path);
      request.response.statusCode = status;
      request.response.write(status == 200 ? '{"status":"UP"}' : '{"status":"DOWN"}');
      unawaited(request.response.close());
    });
    final client = HealthClient(Uri(scheme: 'http', host: '127.0.0.1', port: server.port));
    expect(await client.read(), HealthState.ready);
    status = 503;
    expect(await client.read(), HealthState.unavailable);
    expect(paths, List.filled(2, '/actuator/health/readiness'));
  });

  test('unexpected payload, timeout and insecure remote origins fail closed', () async {
    final server = await HttpServer.bind(InternetAddress.loopbackIPv4, 0);
    addTearDown(() => server.close(force: true));
    var hang = false;
    server.listen((request) {
      if (!hang) {
        request.response.write('{"status":"unexpected"}');
        unawaited(request.response.close());
      }
    });
    final uri = Uri(scheme: 'http', host: '127.0.0.1', port: server.port);
    expect(await HealthClient(uri).read(), HealthState.error);
    hang = true;
    expect(await HealthClient(uri, timeout: const Duration(milliseconds: 70)).read(), HealthState.error);
    expect(await HealthClient(Uri.parse('http://example.org')).read(), HealthState.unconfigured);
  });
}
