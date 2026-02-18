import 'dart:math' as math;

import 'package:flutter/material.dart';

void main() {
  runApp(const InfiniteColorApp());
}

class InfiniteColorApp extends StatelessWidget {
  const InfiniteColorApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Infinite Color Background',
      home: const InfiniteColorScreen(),
      theme: ThemeData.dark(),
    );
  }
}

class InfiniteColorScreen extends StatefulWidget {
  const InfiniteColorScreen({super.key});

  @override
  State<InfiniteColorScreen> createState() => _InfiniteColorScreenState();
}

class _InfiniteColorScreenState extends State<InfiniteColorScreen>
    with SingleTickerProviderStateMixin {
  late final AnimationController _controller;

  @override
  void initState() {
    super.initState();
    _controller = AnimationController(
      vsync: this,
      duration: const Duration(seconds: 5),
    )..repeat();
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: AnimatedBuilder(
        animation: _controller,
        builder: (context, child) {
          final t = _controller.value;

          final hueA = (t * 360 * 2) % 360;
          final hueB = (hueA + 110 + 40 * math.sin(t * 2 * math.pi)) % 360;
          final hueC = (hueA + 220) % 360;

          final colors = [
            HSVColor.fromAHSV(1, hueA, 0.85, 0.95).toColor(),
            HSVColor.fromAHSV(1, hueB, 0.90, 0.85).toColor(),
            HSVColor.fromAHSV(1, hueC, 0.80, 0.90).toColor(),
          ];

          final slide = Tween<double>(begin: -1.0, end: 1.0)
              .transform(Curves.linear.transform(t));

          return Stack(
            children: [
              Positioned.fill(
                child: Container(
                  decoration: BoxDecoration(
                    gradient: LinearGradient(
                      begin: Alignment(-1 + slide, -1),
                      end: Alignment(1 + slide, 1),
                      colors: colors,
                    ),
                  ),
                ),
              ),
              Positioned.fill(
                child: IgnorePointer(
                  child: Container(
                    decoration: BoxDecoration(
                      gradient: RadialGradient(
                        center: Alignment(0.5 * math.sin(t * 2 * math.pi), 0),
                        radius: 1.2,
                        colors: [
                          Colors.white.withValues(alpha: 0.09),
                          Colors.transparent,
                        ],
                      ),
                    ),
                  ),
                ),
              ),
              const Align(
                alignment: Alignment.topCenter,
                child: Padding(
                  padding: EdgeInsets.only(top: 48),
                  child: Text(
                    'Infinite Color Background',
                    style: TextStyle(
                      color: Colors.white,
                      fontSize: 26,
                      fontWeight: FontWeight.w700,
                      shadows: [
                        Shadow(color: Colors.black54, blurRadius: 8),
                      ],
                    ),
                  ),
                ),
              ),
            ],
          );
        },
      ),
    );
  }
}
