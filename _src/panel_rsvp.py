# RSVP "nombres asignados" (panel Eterna) + album del evento. Se corre una sola vez.
import io, re, json, qrcode
s = io.open('index.html', encoding='utf-8', newline='').read()
crlf = '\r\n' in s
s = s.replace('\r\n', '\n')
ref = io.open('../boda-ana-rebeca-y-ramon-uriel/index.html', encoding='utf-8').read()

def cambia(viejo, nuevo, n=1):
    global s
    assert s.count(viejo) == n, (s.count(viejo), viejo[:80])
    s = s.replace(viejo, nuevo)

# 1. HTML del RSVP
a = s.index('        <p id="rsvp-pases-note" style="display:none"></p>')
fin = '        <p id="rsvp-feedback"></p>\n'
b = s.index(fin, a) + len(fin)
s = s[:a] + '''        <div class="rsvp-para" id="rsvp-para" style="display:none">
          <span class="rsvp-para-k">Esta invitación es para</span>
          <p class="rsvp-hi" id="rsvp-hi"></p>
        </div>
        <p id="rsvp-pases-note"></p>
        <div id="rsvp-boxes" style="display:none">
          <div class="rsvp-pases-display">
            <span class="rsvp-pases-label">Pases</span>
            <span class="rsvp-pases-num" id="rsvp-pases-num">1</span>
          </div>
        </div>

        <div id="rsvp-bandeja" style="display:none">
          <div id="rsvp-na" style="display:none">
            <p class="rsvp-ask">Confirma por cada persona</p>
            <div class="rsvp-na-list" id="rsvp-na-list"></div>
          </div>
          <div id="rsvp-px" style="display:none">
            <div class="rsvp-toggle">
              <button class="rsvp-toggle-btn" id="btnYes" type="button" aria-pressed="false">Asistiré</button>
              <button class="rsvp-toggle-btn" id="btnNo" type="button" aria-pressed="false">No podré asistir</button>
            </div>
            <div class="rsvp-cont" id="rsvp-cont" style="display:none">
              <p class="rsvp-cont-nota" id="rsvp-cont-nota"></p>
              <div class="rsvp-cont-ctl">
                <button type="button" id="rsvp-menos" aria-label="Menos pases">&minus;</button>
                <span id="rsvp-cont-n">1</span>
                <button type="button" id="rsvp-mas" aria-label="Más pases">+</button>
              </div>
            </div>
            <div class="rsvp-fields" id="rsvp-fields" style="display:none"></div>
          </div>
          <button class="btn-rsvp" id="rsvp-confirm-btn" type="button">
            <span id="rsvp-btn-text">Enviar confirmación</span>
          </button>
        </div>

        <div class="rsvp-gracias" id="rsvp-gracias" style="display:none" role="status" aria-live="polite">
          <svg class="rsvp-gracias-icon" width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><polyline points="8.5 12.5 11 15 16 9.5"/></svg>
          <p class="rsvp-gracias-title" id="rsvp-gracias-title"></p>
          <p class="rsvp-gracias-sub" id="rsvp-gracias-sub"></p>
          <button class="rsvp-editar-btn" id="rsvp-editar-btn" type="button">Modificar mi respuesta</button>
        </div>

        <p id="rsvp-feedback" role="status" aria-live="polite"></p>
''' + s[b:]

# 2. CSS del RSVP y del album
cambia('.rsvp-deadline-jen{\n', '''#srsvp .rsvp-para{margin:0 0 14px}
#srsvp .rsvp-para-k{display:block;font-family:'Cormorant Garamond',serif;font-weight:700;font-size:14px;letter-spacing:.24em;text-transform:uppercase;color:#7a5b1f}
#srsvp .rsvp-hi{font-family:'Cormorant Garamond',serif;font-weight:700;font-size:33px;line-height:1.2;color:var(--dark);margin:6px 0 0;overflow-wrap:anywhere;text-shadow:0 0 18px rgba(212,175,55,.35)}
#srsvp #rsvp-pases-note{font-size:18px;font-weight:600}
#srsvp #rsvp-pases-note:empty{display:none}
#srsvp .rsvp-pases-num,#srsvp #rsvp-cont-n{font-family:'Cormorant Garamond',serif;font-weight:700;font-variant-numeric:lining-nums}
#srsvp .rsvp-pases-label{font-size:14px}
#srsvp .rsvp-ask{font-family:'Cormorant Garamond',serif;font-weight:700;font-size:20px;color:var(--dark);margin:0 0 12px}
#srsvp .rsvp-na-list{display:grid;gap:12px;max-width:360px;margin:0 auto 20px}
#srsvp .rsvp-na-row{padding:14px 14px 16px;border-radius:14px;border:1.5px solid rgba(183,110,121,.35);background:#fff;transition:border-color .2s,box-shadow .2s}
#srsvp .rsvp-na-name{font-family:'Cormorant Garamond',serif;font-weight:700;font-size:21px;line-height:1.25;color:var(--text);margin:0 0 10px;overflow-wrap:anywhere}
#srsvp .rsvp-na-btns{display:grid;grid-template-columns:1fr 1fr;gap:10px}
#srsvp .rsvp-toggle-btn{min-height:48px;font-size:17px}
#srsvp .rsvp-toggle-btn.on{background:linear-gradient(135deg,#a55e69,#7e3f4a);border-color:#d4af37;color:#fff;box-shadow:0 4px 14px rgba(126,63,74,.28)}
#srsvp .rsvp-na-row.falta,#srsvp .rsvp-input.falta{border-color:#8a2e1f;box-shadow:0 0 0 3px rgba(138,46,31,.14)}
#srsvp .rsvp-cont{margin:0 auto 18px;max-width:340px}
#srsvp .rsvp-cont-nota{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:17px;line-height:1.45;color:var(--text);margin:0 0 10px}
#srsvp .rsvp-cont-ctl{display:inline-flex;align-items:center;gap:20px}
#srsvp .rsvp-cont-ctl button{width:48px;height:48px;border-radius:50%;border:1.5px solid rgba(183,110,121,.45);background:#fff;cursor:pointer;font-size:26px;line-height:1;color:var(--dark)}
#srsvp .rsvp-cont-ctl button:disabled{opacity:.4;cursor:not-allowed}
#srsvp #rsvp-cont-n{font-size:38px;min-width:36px;color:var(--dark)}
#srsvp .rsvp-gracias{max-width:360px;margin:6px auto 0;padding:28px 22px;border-radius:16px;border:1.5px solid rgba(212,175,55,.5);background:#fff}
#srsvp .rsvp-gracias-icon{display:block;margin:0 auto 10px;color:#7a5b1f}
#srsvp .rsvp-gracias-title{font-family:'Cormorant Garamond',serif;font-weight:700;font-size:27px;line-height:1.25;color:var(--dark);margin:0 0 8px}
#srsvp .rsvp-gracias-sub{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:18px;line-height:1.55;color:var(--text);margin:0 0 18px;overflow-wrap:anywhere}
#srsvp .rsvp-editar-btn{min-height:48px;padding:10px 24px;border-radius:50px;border:1.5px solid rgba(183,110,121,.45);background:#fff;cursor:pointer;font-family:'Cormorant Garamond',serif;font-weight:700;font-size:17px;color:var(--dark)}
#srsvp .rsvp-editar-btn:disabled{opacity:.45;cursor:not-allowed}
#srsvp #rsvp-feedback{font-size:17px;color:var(--dark)}
#srsvp #rsvp-feedback.err{color:#8a2e1f}
.rsvp-confetti{position:fixed;top:-14px;z-index:99999;width:9px;height:14px;border-radius:2px;pointer-events:none}
#salbum .album-qr.bloqueado img{filter:blur(7px);opacity:.75}
#salbum .album-qr.bloqueado ~ #albumBtn{pointer-events:none;opacity:.45!important}
#salbum .album-aviso{display:none;font-family:'Cormorant Garamond',serif;font-size:17px;font-style:italic;font-weight:600;line-height:1.6;color:#ecd58a;margin:18px 0 0}
#salbum .album-qr.bloqueado ~ .album-aviso{display:block}
.rsvp-deadline-jen{
''')

# 3. JS del RSVP: modulo ya probado de Ana Rebeca & Ramon Uriel
a = s.index('/* RSVP — PANEL INTEGRATION')
b = s.index('/* MUSICA — Vinilo */')
ra = ref.index('/* RSVP — panel Eterna "nombres asignados"')
rb = ref.index('</script>', ra)
js = ref[ra:rb]
for v, n in [
    ("https://boda-ana-rebeca-y-ramon-uriel.vercel.app", "https://xv-alejandra-perez.vercel.app"),
    ("new Date('2026-12-19T23:59:59-06:00')", "new Date('2027-05-01T23:59:59-05:00')"),
    ("(29 nov 2026)", "(22 dic 2026)"),
    ("if (!$('rsvp')) return;", "if (!$('rsvp-confirm-btn')) return;"),
    ("pídelo a los novios.", "pídelo a la familia."),
    ("Comunícate con los novios.", "Comunícate con la familia."),
    ("['#D4AF37', '#F6E7A6', '#C0C0C0', '#8C8E93', '#9A7520']", "['#D4AF37', '#ECD58A', '#B76E79', '#E9C9CC', '#F6E3E5']"),
]:
    assert js.count(v) == 1, (js.count(v), v)
    js = js.replace(v, n)
s = s[:a] + js.rstrip() + '\n\n' + s[b:]

# 4. Album: QR propio, bloqueado hasta el dia del evento
a = s.index('      <!-- PENDIENTE: reemplazar ALBUM_LINK')
fin = '        Ver &Aacute;lbum\n      </a>\n'
b = s.index(fin, a) + len(fin)
s = s[:a] + '''      <div class="album-qr" id="albumQrWrap" data-fecha="2027-06-01">
        <img id="albumQrImg" src="qr-album.png" alt="Código QR del álbum de fotos" width="172" height="172" style="width:172px;height:172px;border-radius:10px;display:block;">
      </div>
      <a class="btn" id="albumBtn" href="/album" style="background:linear-gradient(135deg,var(--gold),#a8862a);">
        Subir mis fotos
      </a>
      <p class="album-aviso">El álbum de fotos se habilita el día del evento. Regresa aquí y sube todas tus fotos de la noche ✨</p>
''' + s[b:]
t = re.search(r'<p class="album-text">.*?</p>', s, re.S)
s = s[:t.start()] + '<p class="album-text">\n        Ayúdame a guardar cada momento: sube aquí las fotos que tomes durante el evento.\n      </p>' + s[t.end():]
a = s.index('/* ALBUM — QR dinámico */')
b = s.index('/* RSVP — animaciones */')
s = s[:a] + '''/* ALBUM — se desbloquea solo el día del evento (la base además rechaza fotos antes de tiempo) */
(function(){
  var box=document.getElementById('albumQrWrap');
  if(!box) return;
  var p=box.dataset.fecha.split('-');
  if(new Date()<new Date(+p[0],+p[1]-1,+p[2],0,0,0)) box.classList.add('bloqueado');
})();

''' + s[b:]

io.open('index.html', 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)
q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=16, border=2)
q.add_data('https://xv-alejandra-perez.vercel.app/album'); q.make(fit=True)
q.make_image(fill_color='#6e2f47', back_color='white').save('qr-album.png')
json.dump({"redirects": [{"source": "/album", "destination": "https://panel-invitados.vercel.app/subir/xv-alejandra-perez", "permanent": False}]},
          open('vercel.json', 'w'), indent=2)
print('ok', len(s))
