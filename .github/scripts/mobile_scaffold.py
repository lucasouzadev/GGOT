"""Generate pinned Flutter mobile source on the disposable runner."""
import base64
import binascii
import json
from pathlib import Path
import re
import struct
import subprocess
import tempfile
import zlib

def custom_png(width, height, title_icon):
    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data
                + struct.pack(">I", binascii.crc32(kind + data) & 0xffffffff))

    pixels = bytearray()
    for y in range(height):
        pixels.append(0)
        for x in range(width):
            blue = title_icon and width * .23 <= x <= width * .77 and height * .28 <= y <= height * .72
            stripe = blue and (x + y) % max(2, width // 9) == 0
            pixels.extend((166, 190, 203) if stripe else (184, 203, 216) if blue else (23, 25, 28) if title_icon else (250, 249, 245))
    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(pixels)) + chunk(b"IEND", b""))

def main():
    with tempfile.TemporaryDirectory(prefix="ggot-mobile-") as directory:
        app = Path(directory) / "mobile"
        subprocess.run(["flutter", "create", "--platforms=android,ios", "--no-pub",
                        "--project-name=app", "--org=club.ggot", str(app)], check=True)
        android = app / "android/app/build.gradle.kts"
        android.write_text(android.read_text().replace("minSdk = flutter.minSdkVersion", "minSdk = 24"))
        assert "minSdk = 24" in android.read_text()
        manifest = app / "android/app/src/main/AndroidManifest.xml"
        value = manifest.read_text().replace('android:label="app"', 'android:label="GGOT.club"')
        value = value.replace("<application", '<uses-permission android:name="android.permission.INTERNET" />\n    <application', 1)
        manifest.write_text(value)

        project = app / "ios/Runner.xcodeproj/project.pbxproj"
        project.write_text(re.sub(r"IPHONEOS_DEPLOYMENT_TARGET = [\d.]+;",
                                  "IPHONEOS_DEPLOYMENT_TARGET = 15.0;", project.read_text()))
        assert "IPHONEOS_DEPLOYMENT_TARGET = 15.0;" in project.read_text()
        info = app / "ios/Runner/Info.plist"
        value = re.sub(r"(<key>CFBundleDisplayName</key>\s*<string>).*?(</string>)",
                       r"\g<1>GGOT.club\2", info.read_text())
        info.write_text(value)
        framework = app / "ios/Flutter/AppFrameworkInfo.plist"
        if framework.exists():
            framework.write_text(re.sub(r"(<key>MinimumOSVersion</key>\s*<string>)[\d.]+(</string>)",
                                        r"\g<1>15.0\2", framework.read_text()))

        for file in app.rglob("*.png"):
            width, height = struct.unpack(">II", file.read_bytes()[16:24])
            file.write_bytes(custom_png(width, height, "AppIcon" in str(file) or "ic_launcher" in file.name))

        (app / "pubspec.yaml").write_text(
            "name: ggot_mobile\n"
            "publish_to: none\n"
            "version: 0.1.0+1\n"
            "environment:\n  sdk: '>=3.14.2 <4.0.0'\n"
            "dependencies:\n  flutter:\n    sdk: flutter\n"
            "dev_dependencies:\n  flutter_test:\n    sdk: flutter\n"
            "flutter:\n  uses-material-design: true\n"
        )
        subprocess.run(["flutter", "pub", "get"], cwd=app, check=True)
        for file in sorted(app.rglob("*")):
            if not file.is_file() or file.is_symlink():
                continue
            relative = file.relative_to(app).as_posix()
            if not (relative.startswith(("ios/", "android/")) or relative in (".gitignore", "pubspec.yaml", "pubspec.lock")):
                continue
            if ("local.properties" in relative or "xcuserdata/" in relative or ".gradle/" in relative
                    or relative.endswith(("Generated.xcconfig", "flutter_export_environment.sh"))
                    or "GeneratedPluginRegistrant" in relative or "generated_plugin_registrant" in relative
                    or "/ephemeral/" in relative):
                continue
            data = file.read_bytes()
            name = json.dumps({"path": relative, "mode": "100755" if file.stat().st_mode & 0o111 else "100644"})
            print("GGOT_FILE " + name)
            encoded = base64.b64encode(data).decode("ascii")
            for start in range(0, len(encoded), 5000):
                print("GGOT_DATA " + encoded[start:start+5000])
            print("GGOT_END")

if __name__ == "__main__":
    main()
