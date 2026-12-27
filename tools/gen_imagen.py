"""Imágenes destacadas 1200x630 de apostando.top: "cartel de partido" (27/12/2026).

Dos escudos grandes (diseño propio con los colores reales de cada club, nunca el escudo oficial ni una
imitación), los nombres, la fecha y una franja lima que invita a entrar: "Mirá las formaciones".
No muestra el XI: la idea es que en Google Imágenes y Discover den ganas de hacer clic.

Uso: python3 gen.py partidos.json carpeta_salida
partidos.json: lista de objetos con
  slug, home, away (nombre corto), competition, date_label (ej. "Dom 27/12 · 16:00 ARG · 20:00 ESP"),
  lang (es|en|de|it|fr|pt|tr|id|vi), status: "probable" (por defecto) o "confirmado"
  Opcionales: home_colors / away_colors ([principal, secundario, detalle]), home_pattern / away_pattern
  (plain|stripes|halves|hoops|sash|chevron), home_code / away_code (sigla). Si el club está en la tabla CLUBS,
  se usan sus colores reales y se ignoran los del JSON; si no está, se usan los del JSON.
  (home_formation, away_formation, home_xi, away_xi y teaser se aceptan y se ignoran)
Tipografías: Barlow Condensed + IBM Plex Sans Condensed (Fontsource vía npm; se bajan solas).
Nunca escudos oficiales, imitaciones que se confundan con ellos ni fotos de jugadores.
"""
import base64, json, pathlib, subprocess, sys, tarfile
from playwright.sync_api import sync_playwright
from PIL import Image

TAG = {"probable": {"es": "XI probable", "en": "Predicted XI", "de": "Voraussichtliche Elf", "it": "Probabile formazione",
                    "fr": "Onze probable", "pt": "Escalação provável", "tr": "Muhtemel 11", "id": "Prediksi XI", "vi": "Đội hình dự kiến"},
       "confirmado": {"es": "XI confirmado", "en": "Confirmed XI", "de": "Bestätigte Elf", "it": "Formazione ufficiale",
                      "fr": "Onze officiel", "pt": "Escalação confirmada", "tr": "Kesin 11", "id": "XI resmi", "vi": "Đội hình chính thức"}}

CACHE = pathlib.Path.home() / ".cache" / "apfonts"
FONTS = {  # paquete npm -> [(archivo base, peso, estilo, familia css)]
    "@fontsource/barlow-condensed": [("barlow-condensed", 800, "italic", "Barlow"), ("barlow-condensed", 800, "normal", "Barlow"),
                                     ("barlow-condensed", 600, "normal", "Barlow")],
    "@fontsource/ibm-plex-sans-condensed": [("ibm-plex-sans-condensed", 700, "normal", "Plex"), ("ibm-plex-sans-condensed", 500, "normal", "Plex")],
}
SUBSETS = ["latin", "latin-ext", "vietnamese"]


def font_faces():
    CACHE.mkdir(parents=True, exist_ok=True)
    css = []
    for pkg, items in FONTS.items():
        d = CACHE / pkg.split("/")[1]
        if not d.exists():
            try:
                tgz = subprocess.run(["npm", "pack", pkg, "--silent"], cwd=CACHE, capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]
                tmp = CACHE / "tmp"
                subprocess.run(["rm", "-rf", str(tmp)])
                with tarfile.open(CACHE / tgz) as t:
                    t.extractall(tmp)
                (tmp / "package").rename(d)
            except Exception as e:  # sin red: cae a fuentes del sistema
                print("aviso: no se pudo bajar", pkg, e, file=sys.stderr)
                continue
        for base, w, st, fam in items:
            for sub in SUBSETS:
                f = d / "files" / f"{base}-{sub}-{w}-{st}.woff2"
                if f.exists():
                    b64 = base64.b64encode(f.read_bytes()).decode()
                    css.append(f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};src:url(data:font/woff2;base64,{b64}) format('woff2')}}")
    return "\n".join(css)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def lum(hexc):
    h = hexc.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


# Cancha: rectángulo 1104x352 en x 48..1152, y 158..510
CTA = {"es": "Mirá las formaciones, bajas y dudas", "en": "See the line-ups, injuries and doubts",
       "de": "Aufstellungen, Ausfälle und Fragezeichen", "it": "Formazioni, assenze e dubbi",
       "fr": "Compos, absents et incertitudes", "pt": "Escalações, desfalques e dúvidas",
       "tr": "Kadrolar, eksikler ve şüpheliler", "id": "Lihat susunan pemain dan cedera", "vi": "Xem đội hình, chấn thương"}

# Colores reales: (principal, secundario, detalle, patrón, sigla). Patrón según la camiseta/escudo más reconocible.
CLUBS = {
 "manchester united": ("#DA291C", "#FFFFFF", "#000000", "plain", "MUN"), "man united": ("#DA291C", "#FFFFFF", "#000000", "plain", "MUN"),
 "man utd": ("#DA291C", "#FFFFFF", "#000000", "plain", "MUN"),
 "manchester city": ("#6CABDD", "#FFFFFF", "#1C2C5B", "plain", "MCI"), "man city": ("#6CABDD", "#FFFFFF", "#1C2C5B", "plain", "MCI"),
 "nottingham forest": ("#DD0000", "#FFFFFF", "#000000", "plain", "NFO"), "arsenal": ("#EF0107", "#FFFFFF", "#063672", "plain", "ARS"),
 "crystal palace": ("#1B458F", "#C4122E", "#FFFFFF", "halves", "CRY"), "liverpool": ("#C8102E", "#FFFFFF", "#00B2A9", "plain", "LIV"),
 "chelsea": ("#034694", "#FFFFFF", "#DBA111", "plain", "CHE"), "tottenham": ("#FFFFFF", "#132257", "#132257", "plain", "TOT"),
 "aston villa": ("#670E36", "#95BFE5", "#FEE505", "halves", "AVL"), "everton": ("#003399", "#FFFFFF", "#FFFFFF", "plain", "EVE"),
 "fulham": ("#FFFFFF", "#000000", "#CC0000", "plain", "FUL"), "newcastle": ("#000000", "#FFFFFF", "#41B6E6", "stripes", "NEW"),
 "newcastle united": ("#000000", "#FFFFFF", "#41B6E6", "stripes", "NEW"), "west ham": ("#7A263A", "#1BB1E7", "#F3D459", "halves", "WHU"),
 "brighton": ("#0057B8", "#FFFFFF", "#FFCD00", "stripes", "BHA"), "brentford": ("#E30613", "#FFFFFF", "#000000", "stripes", "BRE"),
 "bournemouth": ("#DA291C", "#000000", "#FFFFFF", "stripes", "BOU"), "wolves": ("#FDB913", "#231F20", "#231F20", "plain", "WOL"),
 "sunderland": ("#EB172B", "#FFFFFF", "#000000", "stripes", "SUN"), "leeds": ("#FFFFFF", "#1D428A", "#FFCD00", "plain", "LEE"),
 "burnley": ("#6C1D45", "#99D6EA", "#EDE939", "halves", "BUR"),
 "real madrid": ("#FFFFFF", "#FEBE10", "#00529F", "plain", "RMA"), "barcelona": ("#A50044", "#004D98", "#EDBB00", "stripes", "BAR"),
 "atlético de madrid": ("#CB3524", "#FFFFFF", "#272E61", "stripes", "ATM"), "atletico madrid": ("#CB3524", "#FFFFFF", "#272E61", "stripes", "ATM"),
 "athletic club": ("#EE2523", "#FFFFFF", "#000000", "stripes", "ATH"), "real sociedad": ("#0067B1", "#FFFFFF", "#E4B630", "stripes", "RSO"),
 "real betis": ("#00954C", "#FFFFFF", "#F2C200", "stripes", "BET"), "villarreal": ("#FFE667", "#005187", "#005187", "plain", "VIL"),
 "sevilla": ("#FFFFFF", "#D81022", "#000000", "plain", "SEV"),
 "inter": ("#010E80", "#000000", "#FFFFFF", "stripes", "INT"), "milan": ("#FB090B", "#000000", "#FFFFFF", "stripes", "MIL"),
 "ac milan": ("#FB090B", "#000000", "#FFFFFF", "stripes", "MIL"), "juventus": ("#FFFFFF", "#000000", "#000000", "stripes", "JUV"),
 "napoli": ("#12A0D7", "#FFFFFF", "#003C82", "plain", "NAP"), "roma": ("#8E1F2F", "#F0BC42", "#F0BC42", "plain", "ROM"),
 "lazio": ("#87D8F7", "#FFFFFF", "#15366F", "plain", "LAZ"), "atalanta": ("#1E71B8", "#000000", "#FFFFFF", "stripes", "ATA"),
 "bayern": ("#DC052D", "#FFFFFF", "#0066B2", "plain", "FCB"), "bayern munich": ("#DC052D", "#FFFFFF", "#0066B2", "plain", "FCB"),
 "bayern múnich": ("#DC052D", "#FFFFFF", "#0066B2", "plain", "FCB"), "borussia dortmund": ("#FDE100", "#000000", "#000000", "plain", "BVB"),
 "dortmund": ("#FDE100", "#000000", "#000000", "plain", "BVB"), "bayer leverkusen": ("#E32221", "#000000", "#FFFFFF", "halves", "B04"),
 "leverkusen": ("#E32221", "#000000", "#FFFFFF", "halves", "B04"), "rb leipzig": ("#FFFFFF", "#DD0741", "#001F47", "plain", "RBL"),
 "psg": ("#004170", "#DA291C", "#FFFFFF", "stripes", "PSG"), "paris saint-germain": ("#004170", "#DA291C", "#FFFFFF", "stripes", "PSG"),
 "marseille": ("#FFFFFF", "#2FAEE0", "#2FAEE0", "plain", "OM"), "olympique de marseille": ("#FFFFFF", "#2FAEE0", "#2FAEE0", "plain", "OM"),
 "monaco": ("#E7001D", "#FFFFFF", "#FFFFFF", "halves", "ASM"), "lyon": ("#FFFFFF", "#DA0812", "#14387F", "plain", "OL"),
 "lille": ("#E01E13", "#20325F", "#FFFFFF", "plain", "LOSC"),
}

SHAPE = "M110 6 L206 30 V118 C206 186 166 228 110 250 C54 228 14 186 14 118 V30 Z"


def club(name, colors, pattern, code):
    c = CLUBS.get(name.strip().lower())
    if c:
        return list(c[:3]), c[3], (code or c[4])
    colors = list(colors or ["#FFFFFF", "#0A0F1C"])
    while len(colors) < 3:
        colors.append("#FFFFFF" if lum(colors[0]) < 0.5 else "#0A0F1C")
    return colors, (pattern or "plain"), (code or name.replace(" ", "")[:3].upper())


def shield(name, colors, pattern, code, uid):
    """Escudo de diseño propio (forma genérica) con los colores reales del club. No reproduce el escudo oficial."""
    c1, c2, c3 = colors
    if pattern == "stripes":
        body = f'<rect width="220" height="256" fill="{c1}"/>' + "".join(f'<rect x="{x}" width="28" height="256" fill="{c2}"/>' for x in (40, 96, 152))
        band = c3
    elif pattern == "halves":
        body = f'<rect width="220" height="256" fill="{c1}"/><rect x="110" width="110" height="256" fill="{c2}"/>'
        band = c3
    elif pattern == "hoops":
        body = f'<rect width="220" height="256" fill="{c1}"/>' + "".join(f'<rect y="{y}" width="220" height="26" fill="{c2}"/>' for y in (40, 92, 144, 196))
        band = c3
    elif pattern == "sash":
        body = f'<rect width="220" height="256" fill="{c1}"/><path d="M-20 40 L60 0 L240 210 L160 256 Z" fill="{c2}"/>'
        band = c3
    elif pattern == "chevron":
        body = f'<rect width="220" height="256" fill="{c1}"/><path d="M0 90 L110 160 L220 90 V140 L110 210 L0 140 Z" fill="{c2}"/>'
        band = c3
    else:  # plain: color principal con una banda inferior del secundario
        body = f'<rect width="220" height="256" fill="{c1}"/><rect y="176" width="220" height="80" fill="{c2}"/>'
        band = c3
    plate = "#0A0F1C" if lum(band) > 0.5 else band
    txt = "#FFFFFF" if lum(plate) < 0.5 else "#0A0F1C"
    rim = c3 if lum(c3) > 0.08 and c3.upper() != c1.upper() else "#FFFFFF"
    fs = 44 if len(code) <= 3 else 36
    return (f'<svg class="sh" viewBox="0 0 220 256" role="img" aria-label="{esc(name)}"><defs><clipPath id="k{uid}"><path d="{SHAPE}"/></clipPath>'
            f'<linearGradient id="g{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/>'
            f'<stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient></defs>'
            f'<g clip-path="url(#k{uid})">{body}<rect width="220" height="256" fill="url(#g{uid})"/></g>'
            f'<path d="{SHAPE}" fill="none" stroke="#FFFFFF" stroke-width="8"/>'
            f'<path d="{SHAPE}" fill="none" stroke="{rim}" stroke-width="3" transform="translate(110 128) scale(.9) translate(-110 -128)"/>'
            f'<rect x="38" y="98" width="144" height="58" rx="6" fill="{plate}" stroke="#FFFFFF" stroke-width="3"/>'
            f'<text x="110" y="142" text-anchor="middle" font-family="Barlow,sans-serif" font-weight="800" font-size="{fs}" fill="{txt}" letter-spacing="2">{esc(code)}</text></svg>')


TEMPLATE = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{faces}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1200px;height:630px;overflow:hidden;background:#0A0F1C;color:#fff;font-family:Plex,'DejaVu Sans Condensed',sans-serif}}
.bg{{position:absolute;inset:0 0 86px;background:repeating-linear-gradient(90deg,#0C2A1E 0 100px,#0B2519 100px 200px)}}
.bg:before{{content:"";position:absolute;left:50%;top:0;bottom:0;border-left:2px solid rgba(255,255,255,.14)}}
.bg:after{{content:"";position:absolute;left:50%;top:50%;width:230px;height:230px;margin:-115px 0 0 -115px;border:2px solid rgba(255,255,255,.14);border-radius:50%}}
.bg i{{position:absolute;inset:0;background:radial-gradient(70% 90% at 50% 45%,transparent 30%,rgba(10,15,28,.85) 100%)}}
.top{{position:absolute;left:0;right:0;top:22px;text-align:center;font:700 20px/1 Plex,sans-serif;letter-spacing:4px;text-transform:uppercase;color:#DCE2EE}}
.team{{position:absolute;top:48px;width:480px;text-align:center}}
.team.h{{left:12px}} .team.a{{right:12px}}
.sh{{width:306px;height:356px;filter:drop-shadow(0 10px 18px rgba(0,0,0,.55))}}
.nm{{margin-top:6px;font-family:Barlow,sans-serif;font-weight:800;font-style:italic;text-transform:uppercase;line-height:.92;
  white-space:normal;overflow:hidden;padding:0 4px;text-wrap:balance}}
.mid{{position:absolute;left:50%;top:196px;width:240px;margin-left:-120px;text-align:center}}
.vs{{font-family:Barlow,sans-serif;font-weight:800;font-style:italic;font-size:92px;line-height:1;color:#C8FF2E;text-shadow:0 4px 14px rgba(0,0,0,.6)}}
.when{{margin-top:14px;font-weight:700;font-size:22px;line-height:1.3;color:#fff}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:86px;background:#C8FF2E;color:#0A0F1C;display:flex;align-items:center;
  justify-content:space-between;padding:0 44px}}
.tag{{font-family:Barlow,sans-serif;font-weight:800;font-style:italic;font-size:44px;text-transform:uppercase;white-space:nowrap}}
.cta{{display:flex;align-items:center;gap:14px;font-weight:700;font-size:23px;white-space:nowrap}}
.cta b{{display:inline-flex;width:44px;height:44px;border-radius:50%;background:#0A0F1C;color:#C8FF2E;align-items:center;justify-content:center;font-size:26px}}
</style></head><body>
<div class="bg"><i></i></div>
<div class="top">{competition} · apostando.top</div>
<div class="team h">{hsh}<div class="nm">{home}</div></div>
<div class="mid"><div class="vs">VS</div><div class="when">{date_label}</div></div>
<div class="team a">{ash}<div class="nm">{away}</div></div>
<div class="foot"><div class="tag">{tag}</div><div class="cta">{cta}<b>→</b></div></div>
<script>
var a=document.querySelectorAll(".nm");var s=72;a.forEach(function(x){{x.style.fontSize=s+'px'}});
function over(){{return [].some.call(a,function(x){{var lh=parseFloat(getComputedStyle(x).lineHeight);return x.scrollWidth>x.clientWidth+1||x.scrollHeight>lh*2+4||x.getBoundingClientRect().bottom>536}})}}
while(over()&&s>34){{s-=2;a.forEach(function(x){{x.style.fontSize=s+'px'}});}}
var w=document.querySelector('.when');var ws=22;while(w.scrollWidth>w.clientWidth+1&&ws>15){{ws--;w.style.fontSize=ws+'px';}}
var c=document.querySelector('.cta');var t=document.querySelector('.tag');var cs=23;
while(c.getBoundingClientRect().left<t.getBoundingClientRect().right+24&&cs>15){{cs--;c.style.fontSize=cs+'px';}}
</script></body></html>'''


def render(matches, outdir):
    out = pathlib.Path(outdir); out.mkdir(parents=True, exist_ok=True)
    faces = font_faces()
    files = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        for m in matches:
            lang = m.get("lang", "es")
            st = "confirmado" if str(m.get("status", "probable")).startswith("conf") else "probable"
            hc, hp, hcode = club(m["home"], m.get("home_colors"), m.get("home_pattern"), m.get("home_code"))
            ac, ap, acode = club(m["away"], m.get("away_colors"), m.get("away_pattern"), m.get("away_code"))
            # la fecha puede venir con "·": en el centro va en dos líneas
            dl = esc(m["date_label"]).replace(" · ", "<br>", 1)
            html = TEMPLATE.format(faces=faces, competition=esc(m["competition"]), date_label=dl,
                                   home=esc(m["home"]), away=esc(m["away"]),
                                   hsh=shield(m["home"], hc, hp, hcode, "h"), ash=shield(m["away"], ac, ap, acode, "a"),
                                   tag=esc(TAG[st].get(lang, TAG[st]["en"])), cta=esc(CTA.get(lang, CTA["en"])))
            pg.set_content(html); pg.wait_for_timeout(250)
            png = out / f'{m["slug"]}.png'
            pg.screenshot(path=str(png))
            webp = png.with_suffix(".webp")
            Image.open(png).convert("RGB").save(webp, "WEBP", quality=86, method=6)
            png.unlink()
            files.append(str(webp))
        b.close()
    return files


if __name__ == "__main__":
    print("\n".join(render(json.load(open(sys.argv[1])), sys.argv[2])))
