"""Browser evidence for the original, static M1 reference."""
from html import escape
from pathlib import Path
import re
import subprocess
import tempfile

SOURCE = Path("docs/visual/m1-reference.html")
EVIDENCE = Path("visual-evidence").resolve()

PROBE = """
<script>
const nav = [...document.querySelectorAll('nav a')];
const actions = [...document.querySelectorAll('.actions a')];
const fits = document.documentElement.scrollWidth <= innerWidth;
const names = nav.every(a => a.getAttribute('aria-label') && document.querySelector(a.hash));
const targets = [...nav, ...actions].every(a => a.getBoundingClientRect().height >= 48);
nav[0].focus();
const keyboardFocus = document.activeElement === nav[0] &&
    getComputedStyle(nav[0]).outlineStyle !== 'none';
const marked = nav.filter(a => a.getAttribute('aria-current') === 'page').length === 1;
const result = document.createElement('meta');
result.name = 'ggot-result';
result.content = [fits, names, targets, keyboardFocus, marked, nav.length === 5, innerWidth].join(',');
window.parent.document.head.append(result);
</script>
"""

def chrome(*args):
    return subprocess.run(
        ["google-chrome", "--headless", "--no-sandbox", "--disable-background-networking",
         "--hide-scrollbars", *args],
        check=True, capture_output=True, text=True, timeout=40,
    ).stdout

def viewport_frame(content, width):
    return (
        '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
        '<style>body{margin:0;background:#17191c}iframe{display:block;margin:auto;border:0}</style>'
        '</head><body><iframe title="Referência GGOT" width="' + str(width)
        + '" height="960" srcdoc="' + escape(content, quote=True) + '"></iframe></body></html>'
    )

def main():
    print(subprocess.check_output(["google-chrome", "--version"], text=True).strip())
    EVIDENCE.mkdir(exist_ok=True)
    html = SOURCE.read_text(encoding="utf-8")
    for width, scale in [(360, 100), (360, 200), (768, 100)]:
        styled = html.replace("</head>", f"<style>html{{font-size:{scale}%}}</style></head>")
        with tempfile.TemporaryDirectory() as temporary:
            sample = Path(temporary) / "reference.html"
            sample.write_text(viewport_frame(styled.replace("</body>", PROBE + "</body>"), width), encoding="utf-8")
            size = f"--window-size={max(width, 500)},960"
            dom = chrome(size, "--dump-dom", sample.as_uri())
            marker = re.search(r'<meta name="ggot-result" content="([^"]+)">', dom)
            if marker is None or marker[1] != f"true,true,true,true,true,true,{width}":
                raise RuntimeError(f"Viewport {width}px, root type scale {scale}%: {marker[1] if marker else 'no evidence'}")
            sample.write_text(viewport_frame(styled, width), encoding="utf-8")
            output = EVIDENCE / f"comunidade-sucesso-web-{width}-{scale}.png"
            chrome(size, f"--screenshot={output}", sample.as_uri())
            print(f"PASS {width}px/{scale}%: no horizontal overflow, six DOM checks; {output.name}")

if __name__ == "__main__":
    main()
