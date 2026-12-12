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
    try {
      await tester.pumpWidget(const GgotApp(preview: true));

      for (final tab in Destination.values) {
        final button = find.byKey(ValueKey(tab.name));
        expect(find.byTooltip(tab.label), findsOneWidget);
        expect(tester.getSize(button).width, greaterThanOrEqualTo(48));
        expect(tester.getSize(button).height, greaterThanOrEqualTo(48));
      }
      final action = find.text('Ver coleção');
      for (var attempt = 0; attempt < 8 && action.hitTestable().evaluate().isEmpty; attempt++) {
        await tester.drag(find.byType(ListView), const Offset(0, -120));
        await tester.pumpAndSettle();
      }
      expect(action.hitTestable(), findsOneWidget);
      await tester.tap(action.hitTestable());
      await tester.pumpAndSettle();
      expect(find.text('Sua coleção está vazia.'), findsOneWidget);
      await tester.tap(find.byTooltip('Voltar'));
      await tester.pumpAndSettle();
      await tester.fling(find.byType(ListView), const Offset(0, 500), 900);
      await tester.pumpAndSettle();
      expect(find.text('Uma noite em Vale de Bruma'), findsOneWidget);
      expect(tester.takeException(), isNull);
    } finally {
      semantics.dispose();
    }
  });

  testWidgets('native smoke selectors expose the status and destination labels', (tester) async {
    final semantics = tester.ensureSemantics();
    try {
      await tester.pumpWidget(const GgotApp());
      final status = find.bySemanticsIdentifier('health-status-unconfigured');
      expect(status, findsOneWidget);
      expect(tester.getSemantics(status).label, 'Servidor não configurado');

      for (final tab in Destination.values) {
        await tester.tap(find.byKey(ValueKey(tab.name)));
        await tester.pumpAndSettle();
        final emptyState = find.bySemanticsIdentifier('destination-empty-${tab.name}');
        expect(emptyState, findsOneWidget);
        expect(tester.getSemantics(emptyState).label, tab.emptyMessage);
      }
    } finally {
      semantics.dispose();
    }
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

  testWidgets('overlay actions remain reachable above keyboard insets at 200% text',
      (tester) async {
    tester.view.devicePixelRatio = 1;
    tester.view.physicalSize = const Size(360, 760);
    tester.view.viewInsets = const FakeViewPadding(bottom: 240);
    tester.platformDispatcher.textScaleFactorTestValue = 2;
    addTearDown(tester.view.resetDevicePixelRatio);
    addTearDown(tester.view.resetPhysicalSize);
    addTearDown(tester.view.resetViewInsets);
    addTearDown(tester.platformDispatcher.clearTextScaleFactorTestValue);
    await tester.pumpWidget(const GgotApp(preview: true));

    final action = find.text('Ver coleção');
    for (var attempt = 0;
        attempt < 8 && action.hitTestable().evaluate().isEmpty;
        attempt++) {
      await tester.drag(find.byType(ListView), const Offset(0, -110));
      await tester.pumpAndSettle();
    }
    expect(action.hitTestable(), findsOneWidget);
    expect(tester.getBottomRight(action).dy, lessThanOrEqualTo(520));
    await tester.tap(action.hitTestable());
    await tester.pumpAndSettle();
    expect(find.text('Sua coleção está vazia.'), findsOneWidget);
    expect(tester.takeException(), isNull);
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
