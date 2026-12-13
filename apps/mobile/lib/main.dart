import 'package:flutter/foundation.dart';
import 'package:material_ui/material_ui.dart';

import 'health.dart';
import 'identity.dart';
import 'retro.dart';

void main() {
  const configured = String.fromEnvironment('GGOT_HEALTH_ORIGIN');
  final origin = Uri.tryParse(configured);
  runApp(GgotApp(
    readHealth: origin == null || configured.isEmpty
        ? null
        : HealthClient(origin).read,
    identity: IdentitySession.fromConfiguration(
      issuer: const String.fromEnvironment('GGOT_OIDC_ISSUER'),
      clientId: const String.fromEnvironment('GGOT_OIDC_CLIENT_ID'),
      apiOrigin: const String.fromEnvironment('GGOT_IDENTITY_ORIGIN'),
    ),
    preview: kDebugMode && const bool.fromEnvironment('GGOT_DEMO'),
  ));
}

class GgotApp extends StatelessWidget {
  const GgotApp({super.key, this.readHealth, this.identity, this.preview = false});
  final IdentitySession? identity;
  final ReadHealth? readHealth;
  final bool preview;

  @override
  Widget build(BuildContext context) => MaterialApp(
    debugShowCheckedModeBanner: false,
    title: 'GGOT.club',
    theme: ThemeData(
      brightness: Brightness.light,
      scaffoldBackgroundColor: Retro.canvas,
      colorScheme: ColorScheme.fromSeed(seedColor: Retro.blue, surface: Retro.paper),
    ),
    home: Shell(readHealth: readHealth, identity: identity, preview: kDebugMode && preview),
  );
}

enum Destination {
  community('Comunidade', Icons.play_arrow_rounded, 'Nenhuma publicação para mostrar.'),
  explore('Explorar', Icons.language, 'Nenhum jogo para mostrar.'),
  collection('Coleção', Icons.collections_bookmark_outlined, 'Sua coleção está vazia.'),
  notifications('Notificações', Icons.notifications_none_rounded, 'Você ainda não tem recados.'),
  profile('Perfil', Icons.person_outline, 'Seu perfil ainda não foi configurado.');

  const Destination(this.label, this.icon, this.emptyMessage);
  final String label;
  final IconData icon;
  final String emptyMessage;
}

class Shell extends StatefulWidget {
  const Shell({super.key, this.readHealth, this.identity, required this.preview});
  final IdentitySession? identity;
  final ReadHealth? readHealth;
  final bool preview;

  @override
  State<Shell> createState() => _ShellState();
}

class _ShellState extends State<Shell> {
  final storage = PageStorageBucket();
  final history = <Destination>[];
  Destination current = Destination.community;
  HealthState state = HealthState.unconfigured;

  @override
  void initState() {
    super.initState();
    if (widget.readHealth != null) _refresh();
  }

  Future<void> _refresh() async {
    final read = widget.readHealth;
    if (read == null || state == HealthState.loading) return;
    setState(() => state = HealthState.loading);
    final result = await read();
    if (mounted) setState(() => state = result);
  }

  void _select(Destination next) {
    if (current == next) return;
    setState(() {
      history.add(current);
      current = next;
    });
  }

  void _back() {
    if (history.isEmpty) return;
    setState(() => current = history.removeLast());
  }

  Widget _navItem(Destination item) {
    final selected = item == current;
    return Expanded(
      child: Padding(
        padding: const EdgeInsets.symmetric(horizontal: 2),
        child: Semantics(
          identifier: 'tab-${item.name}',
          selected: selected,
          child: IconButton(
            key: ValueKey(item.name),
            tooltip: item.label,
            onPressed: () => _select(item),
            icon: Icon(item.icon),
            style: IconButton.styleFrom(
              minimumSize: const Size(48, 48),
              tapTargetSize: MaterialTapTargetSize.padded,
              backgroundColor: selected ? Retro.blue : Retro.canvas,
              foregroundColor: selected ? Retro.ink : Retro.paper,
              side: const BorderSide(color: Retro.border),
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14)),
            ).copyWith(
              side: WidgetStateProperty.resolveWith((states) =>
                BorderSide(
                  color: states.contains(WidgetState.focused) ? Retro.paper : Retro.border,
                  width: states.contains(WidgetState.focused) ? 3 : 1,
                )),
            ),
          ),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) => PopScope(
    canPop: history.isEmpty,
    onPopInvokedWithResult: (didPop, _) {
      if (!didPop) _back();
    },
    child: Scaffold(
      resizeToAvoidBottomInset: true,
      body: SafeArea(
        child: Align(
          alignment: Alignment.topCenter,
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 704),
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  Row(children: [
                    if (history.isNotEmpty)
                      IconButton(
                        tooltip: 'Voltar',
                        onPressed: _back,
                        color: Retro.paper,
                        icon: const Icon(Icons.arrow_back),
                      ),
                    const Expanded(child: Text('GGOT.club',
                      style: TextStyle(color: Retro.paper, fontWeight: FontWeight.w700))),
                  ]),
                  const SizedBox(height: 8),
                  Row(children: Destination.values.map(_navItem).toList(growable: false)),
                  const SizedBox(height: 12),
                  Expanded(
                    child: Material(
                      color: Retro.paper,
                      borderRadius: BorderRadius.circular(24),
                      clipBehavior: Clip.antiAlias,
                      child: PageStorage(bucket: storage, child: _content()),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    ),
  );

  Widget _content() => ListView(
    key: PageStorageKey(current.name),
    padding: EdgeInsets.zero,
    children: [
      Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            if (widget.preview)
              const Text('Prévia de desenvolvimento', style: TextStyle(color: Retro.muted)),
            Text(current.label,
              key: const Key('destination-title'),
              style: const TextStyle(fontFamily: 'serif', fontSize: 27, color: Retro.ink)),
            const SizedBox(height: 8),
            if (current == Destination.profile && widget.identity != null)
              IdentityPanel(session: widget.identity!)
            else if (widget.preview && current == Destination.community) ...[
              const Text('Diário de jogo · Lia', style: TextStyle(color: Retro.muted)),
              const Text('Uma noite em Vale de Bruma',
                style: TextStyle(fontFamily: 'serif', fontSize: 21, color: Retro.ink)),
            ] else
              Semantics(
                identifier: 'destination-empty-${current.name}',
                label: current.emptyMessage,
                child: ExcludeSemantics(
                  child: Text(current.emptyMessage, style: const TextStyle(color: Retro.muted)),
                ),
              ),
            const SizedBox(height: 20),
            _HealthPanel(state: state, retry: widget.readHealth == null ? null : _refresh),
          ],
        ),
      ),
      if (current == Destination.community)
        DitherScene(actions: [
          ElevatedButton(
            style: Retro.button(Retro.blue),
            onPressed: () => _select(Destination.collection),
            child: const Text('Ver coleção'),
          ),
          ElevatedButton(
            style: Retro.button(Retro.rose),
            onPressed: () => _select(Destination.explore),
            child: const Text('Explorar jogos'),
          ),
        ]),
    ],
  );
}

class _HealthPanel extends StatelessWidget {
  const _HealthPanel({required this.state, required this.retry});
  final HealthState state;
  final VoidCallback? retry;

  @override
  Widget build(BuildContext context) {
    final label = switch (state) {
      HealthState.unconfigured => 'Servidor não configurado',
      HealthState.loading => 'Verificando conexão',
      HealthState.ready => 'Servidor disponível',
      HealthState.unavailable => 'Servidor temporariamente indisponível',
      HealthState.offline => 'Sem conexão com o servidor',
      HealthState.error => 'Falha ao verificar o servidor',
    };
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Semantics(
          identifier: 'health-status-${state.name}',
          label: label,
          liveRegion: true,
          child: ExcludeSemantics(
            child: Text(label, style: const TextStyle(color: Retro.ink)),
          ),
        ),
        if (state == HealthState.loading)
          MediaQuery.disableAnimationsOf(context)
              ? const LinearProgressIndicator(value: .5)
              : const LinearProgressIndicator(),
        if (retry != null &&
            (state == HealthState.offline || state == HealthState.error || state == HealthState.unavailable))
          TextButton(onPressed: retry, child: const Text('Tentar de novo')),
      ],
    );
  }
}
