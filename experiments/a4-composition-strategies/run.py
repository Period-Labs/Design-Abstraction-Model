from pathlib import Path
import html
import json

ROOT = Path(__file__).parent
FIXTURE = ROOT / "fixture.json"
OUT = ROOT / "outputs"


def load():
    return json.loads(FIXTURE.read_text(encoding="utf-8"))


def text(content, x, y, size, weight=400, fill="#111"):
    return f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}">{html.escape(content)}</text>'


def hero_dominant(m):
    parts = ['<rect width="794" height="1123" fill="white"/>']
    parts += [text("夏のビール祭り",64,105,62,700), text("8.29 SAT — 8.30 SUN",66,158,27,700)]
    parts += ['<rect x="36" y="205" width="722" height="610" rx="18" fill="#d9d9d9"/>', text("PRIMARY VISUAL / HERO DOMINANT",64,255,22,400,"#555")]
    parts += [text("地域のブルワリーが集まる2日間。",64,865,24), text("限定ビールとフードを楽しめます。",64,905,24), '<line x1="64" y1="950" x2="730" y2="950" stroke="#bbb"/>', text("中央公園 芝生広場 / 11:00–20:00",64,1000,23,600)]
    return parts


def editorial(m):
    parts = ['<rect width="794" height="1123" fill="white"/>','<rect x="56" y="64" width="682" height="180" fill="#f2f2f2"/>']
    parts += [text("夏のビール祭り",82,130,54,700), text("8.29 SAT — 8.30 SUN",84,188,25,700)]
    parts += ['<rect x="92" y="292" width="610" height="458" rx="4" fill="#d9d9d9"/>', text("PRIMARY VISUAL / EDITORIAL REGION",120,344,21,400,"#555")]
    parts += [text("地域のブルワリーが集まる2日間。",92,820,22), text("限定ビールとフードを楽しめます。",92,858,22), '<line x1="92" y1="915" x2="300" y2="915" stroke="#888" stroke-width="2"/>', text("中央公園 芝生広場",92,952,21,600), text("11:00–20:00",92,988,21)]
    return parts


def poster_overlay(m):
    parts = ['<rect width="794" height="1123" fill="#111"/>','<rect x="0" y="0" width="794" height="865" fill="#cfcfcf"/>',text("PRIMARY VISUAL / POSTER BACKGROUND REGION",42,70,18,400,"#555"),'<rect x="38" y="610" width="718" height="205" fill="#111" fill-opacity="0.78"/>']
    parts += [text("夏のビール祭り",62,692,68,700,"white"), text("8.29 SAT — 8.30 SUN",64,756,29,700,"white"), text("地域のブルワリーが集まる2日間。",54,928,23,400,"white"), text("限定ビールとフードを楽しめます。",54,967,23,400,"white"), text("中央公園 芝生広場 / 11:00–20:00",54,1042,22,600,"white")]
    return parts


def render(parts):
    return '<svg xmlns="http://www.w3.org/2000/svg" width="794" height="1123" viewBox="0 0 794 1123">\n' + '\n'.join(parts) + '\n</svg>\n'


def main():
    model = load()
    OUT.mkdir(exist_ok=True)
    strategies = {"hero-dominant": hero_dominant, "editorial": editorial, "poster-overlay": poster_overlay}
    for name, fn in strategies.items():
        (OUT / f"{name}.svg").write_text(render(fn(model)), encoding="utf-8")
        print(name)


if __name__ == "__main__":
    main()
