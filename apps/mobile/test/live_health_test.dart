import 'dart:io';
import 'package:flutter_test/flutter_test.dart';
import 'package:ggot_mobile/health.dart';

void main() {
  const origin = String.fromEnvironment('GGOT_E2E_ORIGIN');
  test('Flutter readiness matches the real backend and PostgreSQL state', () async {
    final expected = HealthState.values.byName(Platform.environment['GGOT_EXPECTED_STATE']!);
    final observed = await HealthClient(Uri.parse(origin), timeout: const Duration(seconds: 7)).read();
    expect(observed, expected);
  }, skip: origin.isEmpty ? 'Requires the disposable backend integration runner' : false);
}
