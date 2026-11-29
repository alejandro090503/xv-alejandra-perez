# -*- coding: utf-8 -*-
"""Quita la temática Bridgerton (la clienta no la pidió), hero con asset floral y placeholders Foto N."""
import pathlib, re, sys
P = pathlib.Path(__file__).resolve().parent.parent / "index.html"
s = P.read_text(encoding="utf-8")

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f"[x] {n}x: {old[:80]}")
    s = s.replace(old, new)

# ---- meta ----
rep(" &middot; Donna, Texas &middot; Cr&oacute;nica de Sociedad\">", " &middot; Donna, Texas\">")
rep('content="Queridos y gentiles lectores&hellip; El honor de su presencia se solicita &middot; Donna',
    'content="Con mucha ilusi&oacute;n te invito a celebrar mis XV a&ntilde;os &middot; Donna')

# ---- bienvenida (antes crónica) ----
a = s.index('      <!-- LOGO BRIDGERTON')
b = s.index('      <div class="cr-letter" id="crLetter">')
s = s[:a] + '''      <div class="intro-whistle rv" style="font-family:'Cormorant Garamond',serif;font-style:italic;font-weight:600;font-size:13px;letter-spacing:3px;text-transform:uppercase;color:#7a5b1f;margin-bottom:16px;">Bienvenidos</div>
''' + s[b:]
a = s.index('<p class="intro-text cr-text" id="crText">')
b = s.index('</p>', a) + 4
s = s[:a] + ('<p class="intro-text cr-text" id="crText"><span class="intro-drop cr-drop" id="crDrop">C</span>on la bendici&oacute;n de Dios y el amor de mis padres, '
             'llega uno de los d&iacute;as m&aacute;s especiales de mi vida: mis *quince* *a&ntilde;os.* Quiero vivirlo rodeada de las personas que quiero, '
             'por eso me har&iacute;a muy feliz que me acompa&ntilde;es a celebrar este sue&ntilde;o hecho realidad. '
             '&iexcl;Te espero para compartir juntos una noche *inolvidable!*</p>') + s[b:]
a = s.index('        <div class="cr-sign" id="crSign">')
b = s.index('</div>', s.index('cr-sign-name', a)) + len('</div>')
s = s[:a] + '''        <div class="cr-sign" id="crSign">
          <span class="cr-sign-pre">Con cari&ntilde;o,</span>
          <span class="cr-sign-name"><span class="cr-sign-ink cr-sign-serif">Alejandra</span><i class="cr-nib" aria-hidden="true"></i></span>
        </div>''' + s[b:]
rep('<li><a href="#sintro">Cr&oacute;nica</a></li>', '<li><a href="#sintro">Bienvenida</a></li>')

# ---- dress code moderno ----
rep('<div class="dc-subtitle rv">Gala de Sociedad</div>', '<div class="dc-subtitle rv">Elegante</div>')
rep('<!-- DRESS CODE — ilustraciones regencia Bridgerton, sin cards -->', '<!-- DRESS CODE — dibujos formales -->')
s = re.sub(r'<!-- CABALLERO — lámina de moda Regencia[^>]*-->', '<!-- CABALLERO -->', s)
s = re.sub(r'<!-- DAMA — lámina de moda Regencia[^>]*-->', '<!-- DAMA -->', s)
rep('<img src="caballero.png?v=2" alt="Caballero estilo Regencia Bridgerton" loading="lazy">',
    '<img src="dc-caballero.png?v=3" alt="Caballero con traje formal" loading="lazy">')
rep('<img src="dama.png?v=2" alt="Dama estilo Regencia Bridgerton" loading="lazy">',
    '<img src="dc-dama.png?v=3" alt="Dama con vestido largo" loading="lazy">')

# ---- texto no niños ----
rep('hemos pensado esta velada de gala como', 'hemos pensado esta celebraci&oacute;n como')
rep('una celebraci&oacute;n para disfrutarse entre adultos', 'una noche para disfrutarse entre adultos')

# ---- hero: asset floral (sin foto) ----
rep("background:url('foto-hero.jpg') center 22%/cover no-repeat;", "background:url('hero-flores.jpg') center center/cover no-repeat;")

# ---- placeholders Foto N ----
def ph(n):
    return f'<div class="ph-foto" role="img" aria-label="Foto {n} pendiente"><span>Foto {n}</span></div>'
rep('<img class="portrait-img" src="foto-retrato.jpg" alt="Alejandra P&eacute;rez Trevi&ntilde;o" loading="lazy">',
    ph(1).replace('ph-foto"', 'ph-foto ph-oval"'))
for n, f in [(2, 'foto-bebe.jpg'), (3, 'foto-nina.jpg'), (4, 'foto-ballet.jpg'), (5, 'foto-teen.jpg')]:
    m = re.search(r'<img src="' + re.escape(f) + r'"[^>]*>', s)
    s = s[:m.start()] + ph(n) + s[m.end():]
s, k = re.subn(r'<div class="photo-moment rv" hidden data-pendiente="foto de la clienta">', '<div class="photo-moment rv ph-moment">', s)
assert k == 4, k
s = s.replace('<div class="pm-cap">El comienzo de todo</div>', '<div class="pm-cap">El comienzo de todo</div>')

css = r'''
/* === sin Bridgerton: hero floral + placeholders de fotos === */
.wrap{background-image:none !important}
.ph-foto{width:100%;aspect-ratio:4/5;display:flex;align-items:center;justify-content:center;
  background:linear-gradient(150deg,#fffaf8 0%,#f6e3e5 55%,#efd9b8 100%);border:1.5px dashed rgba(183,110,121,.55)}
.ph-foto span{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:30px;letter-spacing:2px;color:#9c5560}
.ph-oval{position:absolute;inset:0;width:100%;height:100%;aspect-ratio:auto;border-radius:50%}
.ph-moment .ph-foto{aspect-ratio:4/3;border-left:none;border-right:none}
.ph-moment::after{display:none}
.cr-sign-serif{font-family:'Cormorant Garamond',serif !important;font-weight:600;font-size:34px !important;letter-spacing:1px}
'''
last = s.rindex('</style>', 0, s.index('</head>'))
s = s[:last] + css + s[last:]
P.write_text(s, encoding="utf-8")
print("ok")
