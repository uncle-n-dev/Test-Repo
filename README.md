# Infinite Color Background (Flutter)

A simple Flutter app you can open in VS Code. It renders a full-screen animated background that keeps moving and continuously shifts through colors forever.

## Run in VS Code

1. Install Flutter SDK and set up your platform (Android/iOS/web/desktop).
2. Open this folder in VS Code.
3. Run:

```bash
flutter pub get
flutter run
```

## Files

- `pubspec.yaml` – Flutter package config.
- `lib/main.dart` – App code for the animated, infinite color background.

## Behavior

- A full-screen gradient slides continuously.
- The gradient colors are generated from rotating HSV hues.
- Colors never stop changing, creating an infinite palette effect.
