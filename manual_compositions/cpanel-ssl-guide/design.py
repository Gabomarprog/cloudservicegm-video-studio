"""Tutorial visual con capturas reales de cPanel: solicitar Let's Encrypt desde SSL/TLS Certificates."""
from __future__ import annotations

# Capturas originales de la documentación/soporte de cPanel y una comprobación
# de navegador real. No se recrean ni se simulan pantallas del panel.
CPANEL_WIZARD = "https://support.cpanel.net/hc/article_attachments/39103254642583"
CPANEL_DOMAIN_SELECT = "https://support.cpanel.net/hc/article_attachments/41133286120215"
CPANEL_LE_ACTION = "https://support.cpanel.net/hc/article_attachments/41133286120471"
BROWSER_SECURE = "https://help.upguard.com/hubfs/Knowledge%20Base%20Import/downloads_intercomcdn_comio228519174dda45a6b5c076392feeedf4bimage-2.png"

def build_design(duration, words, groups, title):
    cuts = [0, .12, .245, .385, .525, .675, .805, .91, 1]
    copy = [
        ("CONTINUAMOS CON EL SSL GRATIS", "AHORA VAMOS A CPANEL", "Un recorrido visual por la opción real de Let's Encrypt"),
        ("ANTES DE SOLICITARLO", "EL DOMINIO DEBE APUNTAR AL SERVIDOR", "La validación necesita que el dominio llegue correctamente a tu servidor"),
        ("DENTRO DE CPANEL", "ABRE SSL/TLS CERTIFICATES", "En la interfaz nueva, el asistente aparece en la pestaña Wizard"),
        ("PASO 1", "SELECCIONA TU DOMINIO", "Marca el dominio que quieres proteger y continúa"),
        ("PASO 2", "ELIGE LET'S ENCRYPT CERTIFICATE", "Esta opción debe estar habilitada por el proveedor de hosting"),
        ("VALIDACIÓN", "CPANEL COMPRUEBA EL DOMINIO", "Si la validación es correcta, solicita e instala el certificado"),
        ("COMPROBACIÓN FINAL", "VERIFICA QUE CARGUE POR HTTPS", "Comprueba la conexión segura desde el navegador"),
        ("UN DETALLE IMPORTANTE", "¿NO APARECE LET'S ENCRYPT?", "Tu proveedor debe habilitar AutoSSL y configurarlo con Let's Encrypt"),
    ]
    scenes = []
    for i, (label, headline, detail) in enumerate(copy):
        a, b = duration * cuts[i], duration * cuts[i + 1]
        scenes.append({
            "start": round(a, 3), "end": round(b, 3),
            "label": label, "headline": headline, "detail": detail,
            "markup": _visual(i), "animation": _animation(i, a, b)
        })

    cues = [
        ("pop-medium-in", .02, -11),
        ("whoosh-medium-soft", .12, -11),
        ("click-tap-medium", .245, -12),
        ("click-tap-medium", .385, -13),
        ("notification-success-soft", .525, -11),
        ("digital-process-subtle", .675, -12),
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
        radial-gradient(ellipse at 12% 18%,rgba(38,128,255,.24),transparent 38%),
        radial-gradient(ellipse at 88% 78%,rgba(44,222,198,.15),transparent 39%),
        linear-gradient(145deg,#081426,#101e35 52%,#07101d);
    }
    #root:before{
      content:"";position:absolute;inset:0;pointer-events:none;opacity:.13;
      background-image:linear-gradient(rgba(150,196,255,.16) 1px,transparent 1px),
      linear-gradient(90deg,rgba(150,196,255,.16) 1px,transparent 1px);
      background-size:52px 52px;
      mask-image:linear-gradient(to bottom,transparent,#000 14%,#000 86%,transparent);
    }
    .manual-scene{background:radial-gradient(ellipse at 50% 60%,rgba(30,113,190,.13),transparent 68%)}
    .manual-scene-kicker{color:#65e3d6;text-shadow:0 0 24px rgba(53,220,210,.28)}
    .manual-scene-headline{color:#f6faff;text-shadow:0 7px 34px #020916;letter-spacing:-2.7px}
    .manual-scene-detail{color:#c4d5e8;text-shadow:0 3px 14px #050b16}
    .manual-scene-index{color:#65e3d6}
    .manual-scene-index:after{content:"  ·  CLOUDSERVICEGM";font-size:13px;letter-spacing:2px;color:#a9bfd9;opacity:.76}

    .cp-art{position:absolute;left:0;right:0;top:420px;height:1000px;display:flex;align-items:center;justify-content:center}
    .cp-stage{position:relative;width:930px;max-width:96%;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:20px}
    .cp-screen{
      position:relative;width:100%;padding:12px;border-radius:26px;
      border:2px solid rgba(112,225,255,.75);
      background:linear-gradient(145deg,rgba(21,40,67,.98),rgba(7,17,32,.98));
      box-shadow:0 28px 85px rgba(0,0,0,.52),0 0 36px rgba(52,194,255,.19);
      overflow:hidden;
    }
    .cp-screen img{display:block;width:100%;height:auto;max-height:625px;object-fit:contain;border-radius:12px;background:#fff}
    .cp-screen.wide img{max-height:540px}
    .cp-screen.compact{width:100%;max-width:900px}
    .cp-screen.compact img{max-height:220px}
    .cp-screen.browser img{max-height:590px}
    .cp-auth{
      align-self:flex-start;display:inline-flex;align-items:center;gap:10px;
      padding:10px 17px;border-radius:999px;background:rgba(5,17,32,.9);
      border:1px solid rgba(101,227,214,.55);color:#d9f9f5;
      font:800 18px Arial,sans-serif;letter-spacing:1px;text-transform:uppercase;
      box-shadow:0 8px 28px rgba(0,0,0,.3)
    }
    .cp-auth:before{content:"";width:9px;height:9px;border-radius:50%;background:#65e3d6;box-shadow:0 0 14px #65e3d6}
    .cp-note{
      max-width:850px;padding:13px 22px;border-radius:16px;text-align:center;
      color:#e9f4ff;background:rgba(6,17,33,.92);
      border:1px solid rgba(112,225,255,.45);
      font:700 23px/1.2 Arial,sans-serif;box-shadow:0 12px 35px #0007
    }
    .cp-callout{
      position:absolute;z-index:5;border:5px solid #ffcb61;border-radius:12px;
      box-shadow:0 0 0 1000px rgba(2,8,18,.10),0 0 26px rgba(255,190,72,.55);
      pointer-events:none
    }
    .cp-callout:after{
      content:"";position:absolute;width:18px;height:18px;border-right:5px solid #ffcb61;
      border-bottom:5px solid #ffcb61;right:-12px;top:-12px;transform:rotate(-45deg)
    }
    .cp-pointer{
      position:absolute;z-index:6;width:0;height:0;border-left:0;border-right:30px solid transparent;
      border-top:48px solid #ffcb61;filter:drop-shadow(0 4px 6px #0009);pointer-events:none
    }
    .cp-step{
      position:absolute;z-index:7;right:20px;top:18px;padding:9px 15px;border-radius:999px;
      background:#ffcb61;color:#132238;font:900 17px Arial,sans-serif;letter-spacing:1px
    }
    .cp-browser-check{
      position:absolute;left:5%;right:5%;bottom:5%;padding:15px 20px;border-radius:16px;
      background:rgba(7,24,43,.93);border:1px solid #65e3d6;color:#e9fffb;
      font:800 22px Arial,sans-serif;text-align:center
    }
    .cp-browser-check b{color:#65e3d6}
    """

def _screen(url, alt, extra="", overlays=""):
    return (
        f'<div class="cp-art"><div class="cp-stage">'
        f'<div class="cp-screen {extra}"><img src="{url}" alt="{alt}" loading="eager"/>'
        f'{overlays}</div>'
        f'<div class="cp-auth">Captura real · cPanel / soporte oficial</div>'
        f'</div></div>'
    )

def _visual(i):
    if i == 0:
        return _screen(
            CPANEL_WIZARD,
            "Captura oficial de cPanel mostrando la pestaña Wizard y el botón Let's Encrypt Certificate",
            "wide",
            '<div class="cp-step">INTERFAZ CPANEL</div>'
        )
    if i == 1:
        return _screen(
            CPANEL_DOMAIN_SELECT,
            "Captura oficial de cPanel con la lista de dominios y casillas para seleccionarlos",
            "wide",
            '<div class="cp-step">ANTES DE CONTINUAR</div>'
        )
    if i == 2:
        return _screen(
            CPANEL_WIZARD,
            "Captura oficial de cPanel de SSL/TLS Certificates con la pestaña Wizard visible",
            "wide",
            '<div class="cp-step">WIZARD</div>'
        )
    if i == 3:
        return _screen(
            CPANEL_DOMAIN_SELECT,
            "Captura oficial de cPanel para seleccionar el dominio que se va a proteger",
            "wide",
            '<div class="cp-step">SELECCIONA EL DOMINIO</div>'
        )
    if i == 4:
        return _screen(
            CPANEL_LE_ACTION,
            "Captura oficial de cPanel donde aparece la opción Let's Encrypt Certificate",
            "compact",
            '<div class="cp-step">OPCIÓN GRATUITA</div>'
        )
    if i == 5:
        return _screen(
            CPANEL_WIZARD,
            "Captura oficial de cPanel con la opción Let's Encrypt Certificate dentro del asistente",
            "wide",
            '<div class="cp-step">VALIDACIÓN DEL DOMINIO</div>'
        )
    if i == 6:
        return (
            '<div class="cp-art"><div class="cp-stage">'
            '<div class="cp-screen browser"><img src="' + BROWSER_SECURE +
            '" alt="Captura real del navegador mostrando conexión segura y certificado válido"/>'
            '<div class="cp-browser-check">COMPRUEBA LA CONEXIÓN: <b>HTTPS ACTIVO</b></div></div>'
            '<div class="cp-auth">Ejemplo real de comprobación en navegador</div>'
            '</div></div>'
        )
    return _screen(
        CPANEL_WIZARD,
        "Captura oficial de cPanel mostrando la opción Let's Encrypt Certificate",
        "wide",
        '<div class="cp-step">DISPONIBILIDAD SEGÚN PROVEEDOR</div>'
    )

def _animation(i, start, end):
    s = f"#manual-scene-{i} "
    plans = [
        [
            (".cp-screen","y:150,scale:.82,rotationX:10,autoAlpha:0","y:0,scale:1,rotationX:0,autoAlpha:1,duration:.8,ease:'power3.out'",0),
            (".cp-auth","x:-80,autoAlpha:0","x:0,autoAlpha:1,duration:.55,ease:'power2.out'",.55),
        ],
        [
            (".cp-screen","x:120,scale:.86,autoAlpha:0","x:0,scale:1,autoAlpha:1,duration:.8,ease:'power3.out'",0),
            (".cp-step","scale:.7,autoAlpha:0","scale:1,autoAlpha:1,duration:.5,ease:'back.out(1.8)'",.75),
            (".cp-auth","y:35,autoAlpha:0","y:0,autoAlpha:1,duration:.55,ease:'power2.out'",.95),
        ],
        [
            (".cp-screen","scale:.9,y:100,autoAlpha:0","scale:1,y:0,autoAlpha:1,duration:.75,ease:'back.out(1.35)'",0),
            (".cp-step","scale:0,rotation:-10,autoAlpha:0","scale:1,rotation:0,autoAlpha:1,duration:.55,ease:'back.out(1.8)'",.65),
            (".cp-auth","x:-60,autoAlpha:0","x:0,autoAlpha:1,duration:.5,ease:'power2.out'",.85),
        ],
        [
            (".cp-screen","x:-130,rotationY:12,autoAlpha:0","x:0,rotationY:0,autoAlpha:1,duration:.8,ease:'power3.out'",0),
            (".cp-step","scale:.7,autoAlpha:0","scale:1,autoAlpha:1,duration:.5,ease:'back.out(1.8)'",.7),
            (".cp-auth","y:30,autoAlpha:0","y:0,autoAlpha:1,duration:.5,ease:'power2.out'",.95),
        ],
        [
            (".cp-screen","scale:.75,y:100,autoAlpha:0","scale:1,y:0,autoAlpha:1,duration:.8,ease:'back.out(1.4)'",0),
            (".cp-step","scale:0,rotation:9,autoAlpha:0","scale:1,rotation:0,autoAlpha:1,duration:.55,ease:'back.out(1.8)'",.6),
            (".cp-auth","x:-65,autoAlpha:0","x:0,autoAlpha:1,duration:.5,ease:'power2.out'",.85),
        ],
        [
            (".cp-screen","y:120,scale:.86,autoAlpha:0","y:0,scale:1,autoAlpha:1,duration:.8,ease:'power3.out'",0),
            (".cp-step","scale:.6,autoAlpha:0","scale:1,autoAlpha:1,duration:.5,ease:'back.out(1.8)'",.7),
            (".cp-auth","x:70,autoAlpha:0","x:0,autoAlpha:1,duration:.5,ease:'power2.out'",.95),
        ],
        [
            (".cp-screen","scale:.84,y:100,autoAlpha:0","scale:1,y:0,autoAlpha:1,duration:.85,ease:'power3.out'",0),
            (".cp-browser-check","y:70,autoAlpha:0","y:0,autoAlpha:1,duration:.6,ease:'back.out(1.4)'",1.0),
            (".cp-auth","y:35,autoAlpha:0","y:0,autoAlpha:1,duration:.5,ease:'power2.out'",1.3),
        ],
        [
            (".cp-screen","x:120,rotationY:-10,scale:.86,autoAlpha:0","x:0,rotationY:0,scale:1,autoAlpha:1,duration:.8,ease:'power3.out'",0),
            (".cp-step","scale:.7,autoAlpha:0","scale:1,autoAlpha:1,duration:.5,ease:'back.out(1.8)'",.7),
            (".cp-auth","y:30,autoAlpha:0","y:0,autoAlpha:1,duration:.5,ease:'power2.out'",.95),
        ],
    ]
    out=[]
    for selector, frm, to, offset in plans[i]:
        out.append(f'tl.fromTo("{s}{selector}",{{{frm}}},{{{to}}},{start+offset:.3f});')
    return "".join(out)
