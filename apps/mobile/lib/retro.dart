import 'package:material_ui/material_ui.dart';

abstract final class Retro {
  static const canvas = Color(0xff17191c);
  static const paper = Color(0xfffaf9f5);
  static const ink = Color(0xff282b30);
  static const muted = Color(0xff62656b);
  static const blue = Color(0xffb8cbd8);
  static const rose = Color(0xffd9b7c3);
  static const border = Color(0xff858990);

  static ButtonStyle button(Color background) => ElevatedButton.styleFrom(
    backgroundColor: background,
    foregroundColor: ink,
    minimumSize: const Size(48, 48),
    shape: const StadiumBorder(side: BorderSide(color: ink)),
    padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 10),
  );
}

class DitherScene extends StatelessWidget {
  const DitherScene({super.key, required this.actions});

  final List<Widget> actions;

  @override
  Widget build(BuildContext context) => ConstrainedBox(
    constraints: const BoxConstraints(minHeight: 184),
    child: Stack(
      alignment: Alignment.bottomLeft,
      children: [
        const Positioned.fill(child: CustomPaint(painter: _DitherPainter())),
        const Positioned.fill(
          child: DecoratedBox(
            decoration: BoxDecoration(
              gradient: LinearGradient(
                begin: Alignment.center,
                end: Alignment.bottomCenter,
                colors: [Colors.transparent, Retro.canvas],
              ),
            ),
          ),
        ),
        Padding(
          padding: const EdgeInsets.fromLTRB(16, 88, 16, 16),
          child: Wrap(spacing: 8, runSpacing: 8, children: actions),
        ),
      ],
    ),
  );
}

class _DitherPainter extends CustomPainter {
  const _DitherPainter();

  @override
  void paint(Canvas canvas, Size size) {
    canvas.drawRect(Offset.zero & size, Paint()..color = const Color(0xff465862));
    final dot = Paint()..color = const Color(0xffd7c7a6);
    for (var x = 2.0; x < size.width; x += 6) {
      for (var y = 2.0; y < size.height; y += 6) {
        canvas.drawCircle(Offset(x, y), (x / size.width) * .6 + .35, dot);
      }
    }
  }

  @override
  bool shouldRepaint(_DitherPainter oldDelegate) => false;
}
