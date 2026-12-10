"""Dibuja los .bpmn como SVG y los inserta en ../index.html (entre las marcas
<!--BPMN:INICIO--> y <!--BPMN:FIN-->). También escribe procesos.js para que
bpmn.html funcione al abrirlo como archivo local.

Uso: lo llama _generar_bpmn.py al final; también se puede ejecutar solo.
"""
import os
import json
import re
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

NS = {"bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL",
      "bpmndi": "http://www.omg.org/spec/BPMN/20100524/DI",
      "dc": "http://www.omg.org/spec/DD/20100524/DC",
      "di": "http://www.omg.org/spec/DD/20100524/DI"}

GRUPOS = [
    ("Ciclo del caso", ["19", "20", "21", "23", "26"]),
    ("Canales y casos especiales", ["22", "24", "25", "18"]),
    ("Situación actual", ["00"]),
    ("Acceso", ["01", "02", "03", "04", "05"]),
    ("Pantalla principal por rol", ["06", "07", "08", "09", "10", "11", "12"]),
    ("Mantenedores (CRUD)", ["13", "14", "15", "16", "17"]),
]

DESC = {
    "00": "Hipótesis de cómo se trabaja hoy con la planilla: sin evidencia, sin motivo de descarte y con seguimiento por teléfono. Debe validarse en la reunión de levantamiento.",
    "01": "Unicidad por RUT (guardado como HMAC) más verificación del celular con código SMS. Bloqueo temporal tras varios intentos fallidos.",
    "02": "El dirigente parte como vecino y pide el rol; Secretaría Municipal lo valida contra el registro de organizaciones.",
    "03": "Los vecinos entran con RUT y contraseña; los roles internos agregan un segundo factor. El error es genérico para no revelar qué dato falló.",
    "04": "Recuperación por código al celular registrado. El mensaje no revela si el RUT tiene cuenta.",
    "05": "Cierre manual o automático por inactividad en cuentas de funcionarios.",
    "06": "Menú del vecino. Cada opción es un subproceso; la descarga de sus datos no pide SMS porque ya tiene la sesión iniciada.",
    "07": "Lo del vecino más la vista de su unidad vecinal, sin datos personales de otros vecinos.",
    "08": "App de terreno del inspector, con trabajo sin conexión.",
    "09": "Supervisión del equipo y del sector asignado.",
    "10": "Panel comunal agregado y exportaciones.",
    "11": "Configuración: usuarios, roles, catálogos y bitácora.",
    "12": "Solo lectura de la bitácora y de los accesos a datos personales.",
    "13": "Usuarios internos: no se desactiva a alguien con casos abiertos sin reasignarlos antes.",
    "14": "Categorías con su plazo, revisitas y unidad responsable.",
    "15": "Sectores y unidades vecinales dibujados como polígonos en el mapa.",
    "16": "Unidades municipales que ejecutan los trabajos.",
    "17": "Juntas de vecinos y otras organizaciones.",
    "18": "Tres niveles de exportación; el restringido exige motivo. Al terminar se confirma con un ID (EXP-…), las columnas incluidas, anonimizadas y omitidas, y el registro en la bitácora.",
    "19": "El proceso completo, de la foto del vecino al cierre. La unidad puede devolver el caso con motivo obligatorio; la evidencia queda Por validar y solo con evidencia aprobada el caso pasa a Resuelto. Si el vecino reabre, se conserva el historial.",
    "20": "Detalle de la captura: 1 a 3 fotos solo con cámara, GPS con precisión mínima, sellado de hora y hash, buscador con aviso de riesgo, casos cercanos antes de enviar (misma categoría a 30 m), cola sin conexión y validación de límites.",
    "21": "Check-in del inspector: GPS simulado o lejos del punto bloquea; precisión dudosa permite guardar con advertencia para el supervisor. Sin conexión queda en cola visible; un conflicto al sincronizar se avisa y se conservan ambas versiones.",
    "22": "Para vecinos sin smartphone: el funcionario de OIRS ingresa el caso a su nombre. Sin foto con GPS, la verificación en terreno es obligatoria.",
    "23": "La empresa concesionaria ve solo las órdenes de su contrato, sin datos del vecino. Puede informar un impedimento (la orden queda En pausa y el plazo suspendido). Las fotos exigen comentario y la unidad aprueba o devuelve con motivo: foto o ubicación.",
    "24": "Primero se indica a quién llamar. Si el vecino igual avisa, el caso es crítico: alerta inmediata a la central de turno y escalamiento a la jefatura a los 10 minutos.",
    "25": "La copia de los datos se pide con la sesión iniciada (sin SMS) y se entrega por descarga o al correo verificado, con folio y plazo de 30 días. La supresión anonimiza al usuario sin romper los casos ni las estadísticas públicas.",
    "26": "En la revisita, si el problema sigue, la observación es obligatoria. Si es el mismo problema se reabre el caso con su historial; si es otro problema en el mismo lugar se crea un caso nuevo vinculado.",
}

PREGUNTA = {
    "00": "¿Así se trabaja hoy? ¿Qué pasos faltan o sobran? ¿Quién anota y quién avisa al inspector?",
    "01": "¿Basta RUT + SMS para el piloto, o se exige ClaveÚnica desde el inicio?",
    "02": "¿Secretaría Municipal puede validar dirigentes en un plazo razonable? ¿Qué documento piden?",
    "03": "¿Los funcionarios pueden usar un segundo factor (SMS o app) sin problemas en terreno?",
    "04": "¿El celular registrado es suficiente para recuperar acceso, o se necesita pasar por mesón?",
    "05": "¿15 minutos de inactividad es razonable para los funcionarios en oficina y en terreno?",
    "06": "¿Falta alguna opción que el vecino espere encontrar en su menú?",
    "07": "¿Qué necesita ver un dirigente de su unidad vecinal para la asamblea?",
    "08": "¿El inspector necesita algo más en su inicio del día (ruta, prioridades, revisitas)?",
    "09": "¿El supervisor asigna a mano o basta la asignación automática por sector?",
    "10": "¿Qué indicadores pide hoy la alcaldía o el concejo?",
    "11": "¿Quién será administrador en el municipio y quién lo reemplaza?",
    "12": "¿Quién audita (control interno, jurídico) y cada cuánto revisa la bitácora?",
    "13": "¿Se pueden desactivar funcionarios con casos abiertos o siempre hay que reasignar antes?",
    "14": "¿Qué categorías, plazos y revisitas usaría la unidad en el piloto?",
    "15": "¿Los sectores del municipio coinciden con las unidades vecinales o son otros?",
    "16": "¿Qué unidades reciben casos en el piloto?",
    "17": "¿Existe un registro digital de organizaciones que se pueda importar?",
    "18": "¿Quién puede exportar datos con RUT y con qué motivos válidos?",
    "19": "¿La unidad puede devolver casos? ¿Los tres motivos de devolución son los correctos? ¿Quién aprueba la evidencia?",
    "20": "¿3 reportes por día es un buen límite? ¿30 m es la distancia correcta para detectar casos repetidos?",
    "21": "¿100 m de tolerancia en el check-in es razonable? ¿El supervisor revisará los check-in con advertencia?",
    "22": "¿El mesón OIRS ingresa casos hoy? ¿Qué datos pide al vecino?",
    "23": "¿Qué contratos tienen empresas externas? ¿Los motivos de impedimento cubren los casos reales?",
    "24": "¿Quién atiende de noche y fines de semana? ¿10 minutos es el plazo correcto para escalar?",
    "25": "¿Quién es el encargado de datos personales en el municipio? ¿Plazo de 30 días confirmado por jurídico?",
    "26": "¿Revisitas a 7 y 30 días? ¿El inspector decide si reabrir o crear un caso vinculado, o lo decide el supervisor?",
}


def _q(tag):
    return "{%s}%s" % (NS[tag.split(":")[0]], tag.split(":")[1])


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def tspan_block(lines, cx, cy, lh, cls):
    y0 = cy - (len(lines) - 1) * lh / 2 + 4
    out = []
    for i, ln in enumerate(lines):
        out.append('<text x="%s" y="%.1f" text-anchor="middle" class="%s">%s</text>' % (cx, y0 + i * lh, cls, escape(ln)))
    return "".join(out)


def render(path, uid):
    root = ET.parse(path).getroot()
    proc = root.find("bpmn:process", NS)
    title = root.find("bpmn:collaboration/bpmn:participant", NS).get("name")
    kinds, names, evdef = {}, {}, {}
    for el in proc:
        tag = el.tag.split("}")[1]
        if tag in ("laneSet", "sequenceFlow"):
            continue
        kinds[el.get("id")] = tag
        names[el.get("id")] = el.get("name") or ""
        if el.find("bpmn:timerEventDefinition", NS) is not None:
            evdef[el.get("id")] = "timer"
        if el.find("bpmn:messageEventDefinition", NS) is not None:
            evdef[el.get("id")] = "msg"
    lanes = [(ln.get("id"), ln.get("name")) for ln in proc.find("bpmn:laneSet", NS)]
    flows = {f.get("id"): f.get("name") or "" for f in proc.findall("bpmn:sequenceFlow", NS)}
    plane = root.find("bpmndi:BPMNDiagram/bpmndi:BPMNPlane", NS)
    shapes, edges = {}, []
    for sh in plane.findall("bpmndi:BPMNShape", NS):
        b = sh.find("dc:Bounds", NS)
        lb = sh.find("bpmndi:BPMNLabel/dc:Bounds", NS)
        shapes[sh.get("bpmnElement")] = (tuple(int(float(b.get(k))) for k in "x y width height".split()),
                                         tuple(int(float(lb.get(k))) for k in "x y width height".split()) if lb is not None else None)
    for ed in plane.findall("bpmndi:BPMNEdge", NS):
        pts = [(int(float(w.get("x"))), int(float(w.get("y")))) for w in ed.findall("di:waypoint", NS)]
        lb = ed.find("bpmndi:BPMNLabel/dc:Bounds", NS)
        edges.append((flows[ed.get("bpmnElement")], pts,
                      tuple(int(float(lb.get(k))) for k in "x y".split()) if lb is not None else None))
    pool = [v for k, v in shapes.items() if k.startswith("pool_")][0][0]
    W, H = pool[0] + pool[2] + 20, pool[1] + pool[3] + 20
    m = "ar" + uid
    o = ['<svg class="dg bp" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">' % (W, H, W, H, escape("Diagrama BPMN: " + title, {'"': "&quot;"})),
         '<defs><marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="currentColor"/></marker></defs>' % m]
    x, y, w, h = pool
    o.append('<rect class="lane" x="%d" y="%d" width="%d" height="%d"/>' % (x, y, w, h))
    o.append('<line class="lane" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x + 30, y, x + 30, y + h))
    o.append('<text class="t" transform="translate(%d %d) rotate(-90)" text-anchor="middle">%s</text>' % (x + 19, y + h // 2, escape(title if len(title) < h / 7 else title[: int(h / 7)] + "…")))
    for i, (lid, lname) in enumerate(lanes):
        (lx, ly, lw, lh), _ = shapes[lid]
        if i % 2:
            o.append('<rect class="bpband" x="%d" y="%d" width="%d" height="%d"/>' % (lx + 30, ly, lw - 30, lh))
        if i:
            o.append('<line class="lane" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (lx, ly, lx + lw, ly))
        o.append('<line class="lane" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (lx + 30, ly, lx + 30, ly + lh))
        lines = wrap(lname, max(8, int(lh / 7)))
        for j, ln in enumerate(lines[:3]):
            o.append('<text class="bpl" transform="translate(%d %d) rotate(-90)" text-anchor="middle">%s</text>' % (lx + 13 + j * 12 + (6 if len(lines) == 1 else 0) - (6 if len(lines) > 2 else 0), ly + lh // 2, escape(ln)))
    for nm, pts, lb in edges:
        d = "M" + "L".join("%d,%d" % p for p in pts)
        o.append('<path class="ln" d="%s" marker-end="url(#%s)"/>' % (d, m))
        if nm and lb:
            o.append('<text class="bpe" x="%d" y="%d">%s</text>' % (lb[0], lb[1] + 11, escape(nm)))
    for nid, kind in kinds.items():
        if nid not in shapes:
            continue
        (bx, by, bw, bh), lb = shapes[nid]
        cx, cy = bx + bw // 2, by + bh // 2
        nm = names[nid]
        if kind in ("userTask", "serviceTask", "subProcess"):
            cls = "box" if kind != "serviceTask" else "box bpsvc"
            o.append('<rect class="%s" x="%d" y="%d" width="%d" height="%d" rx="9"/>' % (cls, bx, by, bw, bh))
            if kind == "userTask":
                o.append('<g class="bpi"><circle cx="%d" cy="%d" r="3.2"/><path d="M%d,%dq6,-9 12,0"/></g>' % (bx + 12, by + 10, bx + 6, by + 20))
            elif kind == "serviceTask":
                o.append('<g class="bpi"><circle cx="%d" cy="%d" r="5" style="stroke-width:2.6;stroke-dasharray:2.2 1.7"/><circle cx="%d" cy="%d" r="1.8"/></g>' % (bx + 12, by + 12, bx + 12, by + 12))
            else:
                o.append('<g class="bpi"><rect x="%d" y="%d" width="12" height="12" rx="1"/><path d="M%d,%dh6M%d,%dv6"/></g>' % (cx - 6, by + bh - 15, cx - 3, by + bh - 9, cx, by + bh - 12))
            lines = wrap(nm, 19)
            if len(lines) > 4:
                lines = wrap(nm, 23)[:4]
            ty = cy - (5 if kind == "subProcess" else 0)
            o.append(tspan_block(lines, cx + 4, ty + 1, 11.5, "bpt"))
        elif kind == "exclusiveGateway":
            o.append('<polygon class="gw" points="%d,%d %d,%d %d,%d %d,%d"/>' % (cx, by, bx + bw, cy, cx, by + bh, bx, cy))
            o.append('<path class="ln" style="stroke-width:2" d="M%d,%dL%d,%dM%d,%dL%d,%d"/>' % (cx - 7, cy - 7, cx + 7, cy + 7, cx + 7, cy - 7, cx - 7, cy + 7))
            if nm and lb:
                lines = wrap(nm, 17)
                base = lb[1] + lb[3] - (len(lines) - 1) * 11
                for j, ln in enumerate(lines):
                    o.append('<text class="bpg" x="%d" y="%d" text-anchor="middle">%s</text>' % (lb[0] + lb[2] // 2, base + j * 11, escape(ln)))
        else:
            end = kind == "endEvent"
            inter = kind == "intermediateCatchEvent"
            o.append('<circle class="box" cx="%d" cy="%d" r="18" style="stroke-width:%s"/>' % (cx, cy, "3.5" if end else "1.5"))
            if inter:
                o.append('<circle class="box" cx="%d" cy="%d" r="14.5" style="stroke-width:1.2"/>' % (cx, cy))
            ev = evdef.get(nid)
            if ev == "timer":
                o.append('<g class="bpi"><circle cx="%d" cy="%d" r="9"/><path d="M%d,%dv-6M%d,%dh5"/></g>' % (cx, cy, cx, cy, cx, cy))
            elif ev == "msg":
                o.append('<g class="bpi"><rect x="%d" y="%d" width="16" height="11"/><path d="M%d,%dl8,6l8,-6"/></g>' % (cx - 8, cy - 5, cx - 8, cy - 5))
            if nm and lb:
                for j, ln in enumerate(wrap(nm, 20)[:2]):
                    o.append('<text class="bpe" x="%d" y="%d" text-anchor="middle">%s</text>' % (cx, by + bh + 14 + j * 12, escape(ln)))
    o.append("</svg>")
    return "".join(o), title


def build(here):
    idx = json.load(open(os.path.join(here, "index.json"), encoding="utf-8"))
    by = {it["file"][:2]: it for it in idx}
    parts, xmls = [], {}
    total = len(idx)
    for g, ids in GRUPOS:
        parts.append('<h3>%s</h3>' % escape(g))
        for pid in ids:
            it = by.get(pid)
            if not it:
                continue
            path = os.path.join(here, it["file"])
            xmls[it["file"]] = open(path, encoding="utf-8").read()
            svg, title = render(path, pid)
            root = ET.parse(path).getroot()
            proc = root.find("bpmn:process", NS)
            nlanes = len(proc.find("bpmn:laneSet", NS))
            ntask = sum(1 for el in proc if el.tag.split("}")[1] in ("userTask", "serviceTask", "subProcess"))
            ndec = len(proc.findall("bpmn:exclusiveGateway", NS))
            opened = " open" if pid == "19" else ""
            parts.append(
                '<details class="bpd" id="bpmn-%s"%s><summary><span class="bpn">%s</span> %s <span class="note">%d carriles · %d tareas · %d decisiones</span></summary>'
                '<p>%s</p><p class="ask"><b>Para revisar:</b> %s</p>'
                '<div class="wide bpw">%s</div>'
                '<p class="note"><a href="bpmn/%s" download>Descargar %s</a> (BPMN 2.0: se abre en Bizagi Modeler, Camunda Modeler o bpmn.io)</p></details>'
                % (pid, opened, pid, escape(title), nlanes, ntask, ndec, escape(DESC.get(pid, "")),
                   escape(PREGUNTA.get(pid, "")), svg, it["file"], it["file"]))
    frag = "\n".join(parts)
    p = os.path.join(here, "..", "index.html")
    s = open(p, encoding="utf-8").read()
    a, b = "<!--BPMN:INICIO-->", "<!--BPMN:FIN-->"
    if a in s and b in s:
        s = s[: s.index(a) + len(a)] + "\n" + frag + "\n" + s[s.index(b):]
        s = re.sub(r"Procesos BPMN \(\d+\)", "Procesos BPMN (%d)" % total, s)
        open(p, "w", encoding="utf-8", newline="\n").write(s)
    js = "window.FV_BPMN=" + json.dumps({"list": idx, "xml": xmls, "desc": DESC, "grupos": GRUPOS}, ensure_ascii=False) + ";\n"
    open(os.path.join(here, "procesos.js"), "w", encoding="utf-8", newline="\n").write(js)
    return total


if __name__ == "__main__":
    print(build(os.path.dirname(os.path.abspath(__file__))), "procesos dibujados en index.html")
