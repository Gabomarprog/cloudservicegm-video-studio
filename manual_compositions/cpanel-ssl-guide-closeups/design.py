"""Nueva edición del tutorial cPanel: capturas oficiales locales y zoom guiado."""
from __future__ import annotations

# Capturas originales descargadas desde el soporte oficial de cPanel durante
# el workflow de render. No se recrean ni se simulan elementos de la interfaz.
# Referencias:
# - Captura de interfaz unificada: soporte cPanel, artículo actualizado 1 abr 2026.
# - Selección de dominios y Let's Encrypt: soporte cPanel, artículo 16 jul 2026.
ASSETS = "assets/cpanel"

def build_design(duration, words, groups, title):
    cuts = [0, .12, .245, .385, .525, .675, .805, .91, 1]
    scenes_data = [
        {
            "label": "CONTINUAMOS CON EL SSL GRATIS",
            "headline": "AHORA LO HACEMOS EN CPANEL",
            "detail": "Con la interfaz real y actual de SSL/TLS Certificates",
            "image": "unified-interface.png",
            "alt": "Captura oficial de cPanel de la interfaz unificada SSL/TLS Certificates",
            "source": "CPANEL SUPPORT · INTERFAZ UNIFICADA · 2026",
            "focus": (48, 23, 38, 13),
            "origin": "50% 24%",
            "zoom": 1.55,
            "step": "INTERFAZ REAL"
        },
        {
            "label": "ANTES DE EMPEZAR",
            "headline": "EL DOMINIO DEBE APUNTAR AL VPS",
            "detail": "Si el dominio no llega al servidor, no podrá superar la validación",
            "image": "domain-selection.png",
            "alt": "Captura oficial de cPanel con la lista de dominios para AutoSSL",
            "source": "CPANEL SUPPORT · 16 JUL 2026",
            "focus": (8, 63, 24, 21),
            "origin": "19% 73%",
            "zoom": 1.8,
            "step": "PREPARA EL DOMINIO"
        },
        {
            "label": "PASO 1 · ENTRAR EN SEGURIDAD",
            "headline": "ABRE SSL/TLS CERTIFICATES",
            "detail": "En cPanel 134 y posteriores, las herramientas SSL están reunidas en esta página",
            "image": "unified-interface.png",
            "alt": "Captura oficial de la página unificada SSL/TLS Certificates de cPanel",
            "source": "CPANEL SUPPORT · INTERFAZ 134+",
            "focus": (42, 18, 38, 14),
            "origin": "53% 24%",
            "zoom": 1.7,
            "step": "SECURITY → SSL/TLS"
        },
        {
            "label": "PASO 2 · WIZARD",
            "headline": "SELECCIONA EL DOMINIO",
            "detail": "Marca el dominio que quieres proteger; cPanel realiza la comprobación DCV",
            "image": "domain-selection.png",
            "alt": "Captura oficial cPanel 134 mostrando la selección del dominio para AutoSSL",
            "source": "CPANEL SUPPORT · 16 JUL 2026",
            "focus": (7, 62, 25, 23),
            "origin": "18% 72%",
            "zoom": 1.95,
            "step": "DOMINIO + DCV"
        },
        {
            "label": "PASO 3 · CERTIFICADO",
            "headline": "ELIGE LET'S ENCRYPT",
            "detail": "Selecciona la opción gratuita y continúa con las indicaciones del asistente",
            "image": "lets-encrypt-selection.png",
            "alt": "Captura oficial de cPanel donde se selecciona el certificado gratuito Let's Encrypt",
            "source": "CPANEL SUPPORT · 16 JUL 2026",
            "focus": (25, 43, 53, 24),
            "origin": "52% 54%",
            "zoom": 1.85,
            "step": "LET'S ENCRYPT"
        },
        {
            "label": "VALIDACIÓN",
            "headline": "CPANEL COMPRUEBA EL DOMINIO",
            "detail": "Cuando la validación termina correctamente, el asistente permite emitir el certificado",
            "image": "lets-encrypt-selection.png",
            "alt": "Captura oficial de cPanel sobre la selección y emisión de Let's Encrypt",
            "source": "CPANEL SUPPORT · FLUJO 134+",
            "focus": (30, 48, 48, 22),
            "origin": "55% 56%",
            "zoom": 1.75,
            "step": "VALIDACIÓN DCV"
        },
        {
            "label": "COMPROBACIÓN FINAL",
            "headline": "REVISA EL ESTADO DEL SSL",
            "detail": "En la interfaz unificada puedes comprobar el certificado y su estado",
            "image": "unified-interface.png",
            "alt": "Captura oficial cPanel de la interfaz unificada de certificados y estado SSL",
            "source": "CPANEL SUPPORT · 2026",
            "focus": (51, 42, 36, 20),
            "origin": "66% 52%",
            "zoom": 1.7,
            "step": "ESTADO DEL CERTIFICADO"
        },
        {
            "label": "SI NO APARECE LA OPCIÓN",
            "headline": "TU PROVEEDOR DEBE HABILITARLA",
            "detail": "Necesita SSL Host Installer, AutoSSL y Let's Encrypt como proveedor",
            "image": "lets-encrypt-selection.png",
            "alt": "Captura oficial del selector de Let's Encrypt cuya disponibilidad depende del proveedor",
            "source": "CPANEL SUPPORT · REQUISITOS DEL PROVEEDOR",
            "focus": (25, 43, 53, 24),
            "origin": "52% 54%",
            "zoom": 1.6,
            "step": "CONFIGURACIÓN EN WHM"
        },
    ]

    scenes = []
    for i, item in enumerate(scenes_data):
        start = round(duration * cuts[i], 3)
        end = round(duration * cuts[i + 1], 3)
        scenes.append({
            "start": start,
            "end": end,
            "label": item["label"],
            "headline": item["headline"],
            "detail": item["detail"],
            "markup": _visual(item),
            "animation": _animation(i, start, item),
        })

    cues = [
        ("pop-medium-in", .02, -12),
        ("click-tap-medium", .12, -12),
        ("click-tap-medium", .245, -12),
        ("click-tap-medium", .385, -13),
        ("notification-success-soft", .525, -12),
        ("digital-process-subtle", .675, -13),
        ("shimmer-short-soft", .805, -12),
        ("sting-warm-short", .93, -13),
    ]
    events = [
        {"id": sid, "moment": round(duration * fraction, 3), "gain_db": gain, "label": sid}
        for sid, fraction, gain in cues
        if 0 <= duration * fraction < duration
    ]
    return {"css": _css(), "scenes": scenes, "sfx_events": events}


def _css():
    return r"""
    #root{
      background:
        radial-gradient(ellipse at 10% 12%,rgba(27,103,190,.22),transparent 40%),
        radial-gradient(ellipse at 92% 80%,rgba(36,207,187,.12),transparent 38%),
        linear-gradient(145deg,#071321,#0e1e32 53%,#06101c);
    }
    #root:before{
      content:"";position:absolute;inset:0;pointer-events:none;opacity:.10;
      background-image:linear-gradient(rgba(141,185,225,.2) 1px,transparent 1px),
      linear-gradient(90deg,rgba(141,185,225,.2) 1px,transparent 1px);
      background-size:56px 56px;
      mask-image:linear-gradient(to bottom,transparent,#000 12%,#000 88%,transparent);
    }
    .manual-scene{background:radial-gradient(ellipse at 50% 53%,rgba(25,112,174,.13),transparent 68%)}
    .manual-scene-kicker{
      top:82px!important;color:#79e7db!important;font-size:18px!important;
      letter-spacing:4px!important;text-shadow:0 0 22px rgba(70,220,207,.24)
    }
    .manual-scene-headline{
      top:142px!important;left:55px!important;right:55px!important;
      color:#f6fbff!important;font-size:63px!important;line-height:1.0!important;
      letter-spacing:-2.2px!important;text-shadow:0 7px 30px #020916
    }
    .manual-scene-detail{
      top:302px!important;left:78px!important;right:78px!important;
      color:#c7d8e9!important;font-size:23px!important;line-height:1.22!important;
      text-shadow:0 3px 14px #050b16
    }
    .manual-scene-index{color:#79e7db!important}
    .manual-scene-index:after{
      content:"  ·  CLOUDSERVICEGM";font-size:13px;letter-spacing:2px;
      color:#a9bfd9;opacity:.76
    }

    /* El panel es una fotografía/captura auténtica descargada de cPanel Support. */
    .cp-visual{
      position:absolute;left:0;right:0;top:420px;height:1030px;
      display:flex;align-items:flex-start;justify-content:center
    }
    .cp-layout{
      position:relative;width:1000px;max-width:96%;display:flex;
      flex-direction:column;align-items:center;gap:17px
    }
    .cp-proof{
      align-self:flex-start;display:inline-flex;align-items:center;gap:10px;
      max-width:100%;padding:10px 16px;border-radius:999px;
      background:rgba(4,17,31,.96);border:1px solid rgba(112,228,218,.56);
      color:#e4fffb;font:800 16px/1.1 Arial,sans-serif;letter-spacing:1.15px;
      box-shadow:0 8px 26px rgba(0,0,0,.32)
    }
    .cp-proof:before{
      content:"";width:9px;height:9px;flex:none;border-radius:50%;
      background:#76efcf;box-shadow:0 0 13px #76efcf
    }
    .cp-frame{
      position:relative;width:100%;height:750px;padding:12px;
      border-radius:24px;border:2px solid rgba(122,221,238,.82);
      background:linear-gradient(145deg,#172d47,#081728);
      box-shadow:0 26px 82px rgba(0,0,0,.56),0 0 34px rgba(61,188,231,.18);
      overflow:hidden
    }
    .cp-viewport{
      position:relative;width:100%;height:100%;overflow:hidden;
      border-radius:13px;background:#eef3f8
    }
    .cp-zoom{
      position:absolute;inset:0;width:100%;height:100%;
      transform-origin:50% 50%;will-change:transform
    }
    .cp-zoom img{
      display:block;width:100%;height:100%;object-fit:cover;
      object-position:center center;background:#fff
    }
    .cp-focus{
      position:absolute;z-index:5;pointer-events:none;
      border:5px solid #ffca62;border-radius:12px;
      box-shadow:0 0 0 1200px rgba(2,9,18,.24),0 0 28px rgba(255,195,82,.6);
      opacity:0;transform:scale(.94)
    }
    .cp-focus:after{
      content:"";position:absolute;right:-11px;top:-11px;width:20px;height:20px;
      border-right:5px solid #ffca62;border-top:5px solid #ffca62;
      transform:rotate(0deg)
    }
    .cp-step{
      position:absolute;z-index:8;right:22px;top:20px;max-width:70%;
      padding:11px 16px;border-radius:999px;background:#ffca62;color:#15243a;
      font:900 16px/1 Arial,sans-serif;letter-spacing:1.2px;
      box-shadow:0 8px 24px rgba(0,0,0,.28)
    }
    .cp-footnote{
      max-width:900px;padding:12px 19px;border-radius:15px;
      background:rgba(5,18,33,.93);border:1px solid rgba(112,221,238,.32);
      color:#dcecff;text-align:center;font:700 19px/1.2 Arial,sans-serif;
      box-shadow:0 12px 30px rgba(0,0,0,.24)
    }
    .cp-footnote strong{color:#82efd9}
    """


def _visual(item):
    x, y, w, h = item["focus"]
    image = item["image"]
    alt = item["alt"].replace('"', "&quot;")
    source = item["source"]
    step = item["step"]
    footnote = ""
    if step == "CONFIGURACIÓN EN WHM":
        footnote = '<div class="cp-footnote">Si falta el botón, el proveedor debe activar <strong>SSL Host Installer + AutoSSL + Let\'s Encrypt</strong></div>'
    elif step == "DOMINIO + DCV":
        footnote = '<div class="cp-footnote">La comprobación <strong>DCV</strong> confirma que el dominio puede validarse</div>'
    elif step == "LET\'S ENCRYPT":
        footnote = '<div class="cp-footnote">Es el certificado gratuito que ofrece <strong>Let\'s Encrypt</strong></div>'
    focus = (
        f'<div class="cp-focus" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%"></div>'
    )
    return (
        '<div class="cp-visual"><div class="cp-layout">'
        f'<div class="cp-proof">{source}</div>'
        '<div class="cp-frame"><div class="cp-viewport">'
        f'<div class="cp-zoom"><img src="assets/cpanel/{image}" alt="{alt}"/>'
        f'{focus}</div><div class="cp-step">{step}</div></div></div>'
        f'{footnote}</div></div>'
    )


def _animation(i, start, item):
    origin = item["origin"]
    zoom = item["zoom"]
    focus_in = start + .82
    focus_pulse = start + 1.55
    settle = start + 2.25
    out = [
        f'tl.fromTo("#manual-scene-{i} .cp-frame",'
        f'{{y:125,scale:.91,autoAlpha:0}},'
        f'{{y:0,scale:1,autoAlpha:1,duration:.72,ease:"power3.out"}},{start:.3f});',
        f'tl.fromTo("#manual-scene-{i} .cp-proof",'
        f'{{x:-70,autoAlpha:0}},'
        f'{{x:0,autoAlpha:1,duration:.48,ease:"power2.out"}},{start+.18:.3f});',
        f'tl.fromTo("#manual-scene-{i} .cp-step",'
        f'{{scale:.72,autoAlpha:0}},'
        f'{{scale:1,autoAlpha:1,duration:.45,ease:"back.out(1.8)"}},{start+.42:.3f});',
        f'tl.to("#manual-scene-{i} .cp-zoom",'
        f'{{scale:{zoom},transformOrigin:"{origin}",duration:1.05,ease:"power2.inOut"}},{focus_in:.3f});',
        f'tl.to("#manual-scene-{i} .cp-focus",'
        f'{{autoAlpha:1,scale:1,duration:.42,ease:"power2.out"}},{focus_in+.35:.3f});',
        f'tl.to("#manual-scene-{i} .cp-focus",'
        f'{{scale:1.055,duration:.42,yoyo:true,repeat:1,ease:"sine.inOut"}},{focus_pulse:.3f});',
        f'tl.to("#manual-scene-{i} .cp-zoom",'
        f'{{scale:{zoom+0.10},duration:.75,ease:"sine.inOut"}},{settle:.3f});',
        f'tl.fromTo("#manual-scene-{i} .cp-footnote",'
        f'{{y:28,autoAlpha:0}},'
        f'{{y:0,autoAlpha:1,duration:.5,ease:"power2.out"}},{start+1.25:.3f});'
    ]
    return "".join(out)
