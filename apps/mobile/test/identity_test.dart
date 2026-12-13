import 'package:flutter_test/flutter_test.dart';
import 'package:ggot_mobile/identity.dart';

class _Vault implements IdentityVault {
  String? value;

  @override
  Future<String?> read() async => value;

  @override
  Future<void> write(String value) async => this.value = value;

  @override
  Future<void> clear() async => value = null;
}

void main() {
  test('persists only an accepted account session and restores it', () async {
    final vault = _Vault();
    final session = IdentitySession(
      authorize: () async => 'synthetic-access-value',
      readProfile: (token) async => token == 'synthetic-access-value' ? 'Lia' : null,
      vault: vault,
    );
    expect(await session.restore(), isNull);
    expect(await session.signIn(), 'Lia');
    expect(await session.restore(), 'Lia');
  });

  test('clears a rejected session and allows sign-in again', () async {
    final vault = _Vault()..value = 'expired-fixture';
    final session = IdentitySession(
      authorize: () async => 'replacement-fixture',
      readProfile: (token) async => token == 'replacement-fixture' ? 'Lia' : null,
      vault: vault,
    );
    expect(await session.restore(), isNull);
    expect(vault.value, isNull);
    expect(await session.signIn(), 'Lia');
  });

  test('leaves the existing anonymous shell when configuration is absent', () {
    expect(IdentitySession.fromConfiguration(
      issuer: '',
      clientId: '',
      apiOrigin: '',
    ), isNull);
  });
}
