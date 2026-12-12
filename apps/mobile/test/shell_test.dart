import 'dart:async';
import 'dart:math';

import 'package:material_ui/material_ui.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:ggot_mobile/health.dart';
import 'package:ggot_mobile/main.dart';
import 'package:ggot_mobile/retro.dart';

void main() {
  testWidgets('five named targets, overlay navigation and back at 200% text',
      (tester) async {
    tester.view.devicePixelRatio = 1;
    tester.view.physicalSize = const Size(320, 600);
    tester.platformDispatcher.textScaleFactorTestValue = 2;
    addTearDown(tester.view.resetDevicePixelRatio);
    addTearDown(tester.view.resetPhysicalSize);
    addTearDown(tester.platformDispatcher.clearTextScaleFactorTestValue);
    final semantics = tester.ensureSemantics();
    addTearDown(semantics.dispose);
    await tester.pumpWidget(const GgotApp(preview: true));

    for (final tab in Destination.values) {
      final button = find.byKey(ValueKey(tab.name));
      expect(find.byTooltip(tab.label), findsOneWidget);
      expect(tester.getSize(button).width, greaterThanOrEqualTo(48));
      expect(tester.getSize(button).height, greaterThanOrEqualTo(48));
    }
    await tester.scrollUntilVisible(find.text('Ver coleção'), 100);
    await tester.tap(find.text('Ver coleção'));
    await tester.pumpAndSettle();
    expect(find.text('Sua coleção está vazia.'), findsOneWidget);
    await tester.tap(find.byTooltip('Voltar'));
    await tester.pumpAndSettle();
    await tester.scrollUntilVisible(find.text('Uma noite em Vale de Bruma'), -100);
    expect(find.text('Uma noite em Vale de Bruma'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  testWidgets('offline and retry show only the real health result', (tester) async {
    final probe = Completer<HealthState>();
    var calls = 0;
    await tester.pumpWidget(GgotApp(readHealth: () async {
      calls += 1;
      return calls == 1 ? probe.future : HealthState.ready;
    }));
    expect(find.text('Verificando conexão'), findsOneWidget);
    probe.complete(HealthState.offline);
    await tester.pumpAndSettle();
    expect(find.text('Sem conexão com o servidor'), findsOneWidget);
    await tester.tap(find.text('Tentar de novo'));
    await tester.pumpAndSettle();
    expect(find.text('Servidor disponível'), findsOneWidget);
    expect(find.text('Prévia de desenvolvimento'), findsNothing);
    expect(calls, 2);
  });

  test('paper and action colors meet AA for normal text', () {
    double contrast(Color first, Color second) {
      final a = first.computeLuminance();
      final b = second.computeLuminance();
      return (max(a, b) + .05) / (min(a, b) + .05);
    }
    expect(contrast(Retro.ink, Retro.paper), greaterThanOrEqualTo(4.5));
    expect(contrast(Retro.muted, Retro.paper), greaterThanOrEqualTo(4.5));
    expect(contrast(Retro.ink, Retro.blue), greaterThanOrEqualTo(4.5));
    expect(contrast(Retro.ink, Retro.rose), greaterThanOrEqualTo(4.5));
  });
}
