"""Genera los diagramas BPMN 2.0 (con diagrama/DI) de Ficha del Vecino.

Uso:  python _generar_bpmn.py
Crea un archivo .bpmn por proceso en esta misma carpeta. Los archivos son
BPMN 2.0 estándar: se abren en bpmn.io / Camunda Modeler y se pueden importar
en Bizagi Modeler. Para cambiar un proceso, edite su especificación abajo y
vuelva a ejecutar el script.

Especificación de nodos: (id, tipo, nombre, carril, columna, fila)
  tipos: start, starttimer, startmsg, end, user, service, sub, gw, timer, msg
Especificación de flujos: (origen, destino, etiqueta, opciones)
  opciones: "h" = salir horizontal desde la compuerta; "up" = volver por el
  canal superior del carril destino.
"""
import os
from xml.sax.saxutils import escape

COLW, ROWH, PAD, BOT = 170, 100, 40, 20
X0 = 195  # centro x de la columna 0
SIZE = {"start": (36, 36), "starttimer": (36, 36), "startmsg": (36, 36), "end": (36, 36),
        "timer": (36, 36), "msg": (36, 36), "gw": (50, 50),
        "user": (120, 60), "service": (120, 60), "sub": (120, 60)}


def build(pid, title, lanes, nodes, flows):
    nd = {}
    for n in nodes:
        nid, typ, name, lane, col = n[:5]
        row = n[5] if len(n) > 5 else 0
        nd[nid] = dict(id=nid, typ=typ, name=name, lane=lane, col=col, row=row)
    # alturas de carril
    tops, cur = [], 20
    lane_rows = []
    for li, _ in enumerate(lanes):
        rows = [n["row"] for n in nd.values() if n["lane"] == li] or [0]
        lane_rows.append((min(rows), max(rows)))
        tops.append(cur)
        cur += PAD + (max(rows) - min(rows) + 1) * ROWH + BOT
    total_h = cur - 20
    maxcol = max(n["col"] for n in nd.values())
    total_w = 60 + (maxcol + 1) * COLW + 40
    for n in nd.values():
        mn = lane_rows[n["lane"]][0]
        n["cx"] = X0 + n["col"] * COLW
        n["cy"] = tops[n["lane"]] + PAD + (n["row"] - mn) * ROWH + ROWH // 2
        n["w"], n["h"] = SIZE[n["typ"]]

    def L(n): return (n["cx"] - n["w"] // 2, n["cy"])
    def R(n): return (n["cx"] + n["w"] // 2, n["cy"])
    def T(n): return (n["cx"], n["cy"] - n["h"] // 2)
    def B(n): return (n["cx"], n["cy"] + n["h"] // 2)

    edges = []
    for i, f in enumerate(flows):
        s, t = nd[f[0]], nd[f[1]]
        label = f[2] if len(f) > 2 else ""
        opt = f[3] if len(f) > 3 else ""
        if t["col"] > s["col"] and s["cy"] == t["cy"]:
            pts = [R(s), L(t)]
        elif t["col"] == s["col"]:
            pts = [B(s), T(t)] if t["cy"] > s["cy"] else [T(s), B(t)]
        elif t["col"] > s["col"]:
            if s["typ"] == "gw" and "h" not in opt:
                p0 = B(s) if t["cy"] > s["cy"] else T(s)
                pts = [p0, (s["cx"], t["cy"]), L(t)]
            else:
                x1 = t["cx"] - 85  # centro del pasillo entre columnas
                pts = [R(s), (x1, s["cy"]), (x1, t["cy"]), L(t)]
        else:  # vuelve hacia atrás
            if "up" in opt or t["lane"] == s["lane"]:
                ch = tops[t["lane"]] + 15
                pts = [T(s), (s["cx"], ch), (t["cx"], ch), T(t)]
            elif t["lane"] < s["lane"]:
                ch = tops[s["lane"]] + 15
                pts = [T(s), (s["cx"], ch), (t["cx"], ch), B(t)]
            else:
                ch = tops[t["lane"]] + 15
                pts = [B(s), (s["cx"], ch), (t["cx"], ch), T(t)]
        edges.append(dict(id=f"{pid}_f{i+1}", s=s["id"], t=t["id"], name=label, pts=pts))

    for n in nd.values():
        n["in"] = [e["id"] for e in edges if e["t"] == n["id"]]
        n["out"] = [e["id"] for e in edges if e["s"] == n["id"]]

    tag = {"start": "startEvent", "starttimer": "startEvent", "startmsg": "startEvent",
           "end": "endEvent", "user": "userTask", "service": "serviceTask", "sub": "subProcess",
           "gw": "exclusiveGateway", "timer": "intermediateCatchEvent", "msg": "intermediateCatchEvent"}
    x = []
    a = x.append
    a('<?xml version="1.0" encoding="UTF-8"?>')
    a('<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" '
      'xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" '
      'xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" '
      'xmlns:di="http://www.omg.org/spec/DD/20100524/DI" '
      f'id="def_{pid}" targetNamespace="http://inacap.cl/ficha-del-vecino" '
      'exporter="Ficha del Vecino - generador" exporterVersion="1.0">')
    a(f'  <bpmn:collaboration id="col_{pid}">')
    a(f'    <bpmn:participant id="pool_{pid}" name="{escape(title)}" processRef="proc_{pid}" />')
    a('  </bpmn:collaboration>')
    a(f'  <bpmn:process id="proc_{pid}" name="{escape(title)}" isExecutable="false">')
    a(f'    <bpmn:laneSet id="ls_{pid}">')
    for li, ln in enumerate(lanes):
        a(f'      <bpmn:lane id="{pid}_lane{li}" name="{escape(ln)}">')
        for n in nd.values():
            if n["lane"] == li:
                a(f'        <bpmn:flowNodeRef>{n["id"]}</bpmn:flowNodeRef>')
        a('      </bpmn:lane>')
    a('    </bpmn:laneSet>')
    for n in nd.values():
        tg = tag[n["typ"]]
        a(f'    <bpmn:{tg} id="{n["id"]}" name="{escape(n["name"])}">')
        for e in n["in"]:
            a(f'      <bpmn:incoming>{e}</bpmn:incoming>')
        for e in n["out"]:
            a(f'      <bpmn:outgoing>{e}</bpmn:outgoing>')
        if n["typ"] in ("starttimer", "timer"):
            a(f'      <bpmn:timerEventDefinition id="{n["id"]}_def" />')
        if n["typ"] in ("startmsg", "msg"):
            a(f'      <bpmn:messageEventDefinition id="{n["id"]}_def" />')
        a(f'    </bpmn:{tg}>')
    for e in edges:
        a(f'    <bpmn:sequenceFlow id="{e["id"]}" name="{escape(e["name"])}" sourceRef="{e["s"]}" targetRef="{e["t"]}" />')
    a('  </bpmn:process>')
    a(f'  <bpmndi:BPMNDiagram id="dia_{pid}">')
    a(f'    <bpmndi:BPMNPlane id="pl_{pid}" bpmnElement="col_{pid}">')
    a(f'      <bpmndi:BPMNShape id="pool_{pid}_di" bpmnElement="pool_{pid}" isHorizontal="true">')
    a(f'        <dc:Bounds x="20" y="20" width="{total_w}" height="{total_h}" />')
    a('      </bpmndi:BPMNShape>')
    for li, _ in enumerate(lanes):
        lh = (tops[li + 1] if li + 1 < len(lanes) else 20 + total_h) - tops[li]
        a(f'      <bpmndi:BPMNShape id="{pid}_lane{li}_di" bpmnElement="{pid}_lane{li}" isHorizontal="true">')
        a(f'        <dc:Bounds x="50" y="{tops[li]}" width="{total_w - 30}" height="{lh}" />')
        a('      </bpmndi:BPMNShape>')
    for n in nd.values():
        extra = ' isExpanded="false"' if n["typ"] == "sub" else (' isMarkerVisible="true"' if n["typ"] == "gw" else "")
        bx, by = n["cx"] - n["w"] // 2, n["cy"] - n["h"] // 2
        a(f'      <bpmndi:BPMNShape id="{n["id"]}_di" bpmnElement="{n["id"]}"{extra}>')
        a(f'        <dc:Bounds x="{bx}" y="{by}" width="{n["w"]}" height="{n["h"]}" />')
        if n["typ"] == "gw" and n["name"]:
            a(f'        <bpmndi:BPMNLabel><dc:Bounds x="{n["cx"] - 105}" y="{n["cy"] - 66}" width="80" height="34" /></bpmndi:BPMNLabel>')
        elif SIZE[n["typ"]][0] == 36 and n["name"]:
            a(f'        <bpmndi:BPMNLabel><dc:Bounds x="{n["cx"] - 50}" y="{n["cy"] + 22}" width="100" height="28" /></bpmndi:BPMNLabel>')
        a('      </bpmndi:BPMNShape>')
    for e in edges:
        a(f'      <bpmndi:BPMNEdge id="{e["id"]}_di" bpmnElement="{e["id"]}">')
        for (px, py) in e["pts"]:
            a(f'        <di:waypoint x="{px}" y="{py}" />')
        if e["name"]:
            (x1, y1), (x2, y2) = e["pts"][-2], e["pts"][-1]
            if y1 == y2:
                lx, ly = min(x1, x2) + 6, y1 - 18
            else:
                lx, ly = x1 + 5, (y1 + y2) // 2 - 7
            a(f'        <bpmndi:BPMNLabel><dc:Bounds x="{lx}" y="{ly}" width="60" height="14" /></bpmndi:BPMNLabel>')
        a('      </bpmndi:BPMNEdge>')
    a('    </bpmndi:BPMNPlane>')
    a('  </bpmndi:BPMNDiagram>')
    a('</bpmn:definitions>')
    return "\n".join(x)


# ---------------------------------------------------------------- patrones

def principal(pid, rol, login, inicio, opciones):
    nodes = [("s", "start", "", 0, 0), ("t1", "user", "Ingresar a la aplicación", 0, 1),
             ("login", "sub", login, 0, 2), ("t2", "service", inicio, 0, 3),
             ("g1", "gw", "¿Qué desea hacer?", 0, 4)]
    flows = [("s", "t1"), ("t1", "login"), ("login", "t2"), ("t2", "g1")]
    for i, op in enumerate(opciones):
        nodes.append((f"o{i}", "sub", op, 0, 5, i))
        flows.append(("g1", f"o{i}"))
    nodes += [("g2", "gw", "¿Otra acción?", 0, 6), ("logout", "sub", "Cerrar sesión", 0, 7),
              ("e", "end", "", 0, 8)]
    for i, _ in enumerate(opciones):
        flows.append((f"o{i}", "g2"))
    flows += [("g2", "g1", "Sí"), ("g2", "logout", "No"), ("logout", "e")]
    return (pid, f"Principal {rol}", [rol], nodes, flows)


def crud(pid, entidad, formulario, validar, regla, bloqueo, actor="Administrador"):
    nodes = [
        ("s", "start", "", 0, 0), ("t1", "user", f"Abrir CRUD {entidad}", 0, 1),
        ("t2", "service", f"Listar {entidad.lower()} con filtros", 1, 2),
        ("g1", "gw", "¿Qué acción?", 0, 3), ("ev", "end", "", 0, 3, -1),
        ("t3", "user", f"Crear: {formulario}", 0, 4, 0),
        ("t4", "user", "Modificar: seleccionar y editar", 0, 4, 1),
        ("t5", "user", "Seleccionar y pedir desactivar", 0, 4, 2),
        ("t6", "service", validar, 1, 5, 0),
        ("g2", "gw", "¿Datos válidos?", 1, 6, 0),
        ("t8", "service", "Guardar y registrar en bitácora", 1, 7, 0),
        ("t9", "service", "Mostrar confirmación", 1, 8, 0),
        ("e2", "end", "", 0, 9),
        ("g3", "gw", regla, 1, 6, 2),
        ("t10", "service", bloqueo, 1, 7, 2), ("e3", "end", "", 1, 8, 2),
        ("t11", "service", "Desactivar (no se borra) y registrar en bitácora", 1, 7, 3),
        ("e4", "end", "", 1, 8, 3),
    ]
    flows = [("s", "t1"), ("t1", "t2"), ("t2", "g1"), ("g1", "ev", "Salir"),
             ("g1", "t3", "Crear"), ("g1", "t4", "Modificar"), ("g1", "t5", "Desactivar"),
             ("t3", "t6"), ("t4", "t6"), ("t6", "g2"), ("g2", "t3", "No", "up"),
             ("g2", "t8", "Sí"), ("t8", "t9"), ("t9", "e2"), ("t5", "g3"),
             ("g3", "t10", "Sí"), ("t10", "e3"), ("g3", "t11", "No"), ("t11", "e4")]
    return (pid, f"CRUD {entidad}", [actor, "Sistema"], nodes, flows)


# ---------------------------------------------------------------- procesos

P = []

P.append(("00_proceso_actual_excel", "Proceso actual con Excel (hipótesis a validar)",
          ["Vecino", "Atención municipal (OIRS)", "Inspector", "Jefatura de la unidad"],
          [("s", "start", "", 0, 0), ("t1", "user", "Reclamar por teléfono, correo o en persona", 0, 1),
           ("t2", "user", "Anotar el reclamo en la planilla Excel", 1, 2),
           ("t3", "user", "Avisar al inspector por teléfono o WhatsApp", 1, 3),
           ("t4", "user", "Visitar el lugar (sin evidencia registrada)", 2, 4),
           ("g1", "gw", "¿Corresponde?", 2, 5),
           ("t5", "user", "Informar verbalmente a la jefatura", 2, 6),
           ("t8", "user", "Descartar sin registrar motivo", 2, 6, 1), ("e2", "end", "", 2, 7, 1),
           ("t6", "user", "Coordinar la solución con la cuadrilla", 3, 7),
           ("t7", "user", "Actualizar la planilla (si se recuerda)", 1, 8),
           ("t9", "user", "Llamar para preguntar por su reclamo", 0, 9),
           ("e1", "end", "", 0, 10)],
          [("s", "t1"), ("t1", "t2"), ("t2", "t3"), ("t3", "t4"), ("t4", "g1"),
           ("g1", "t5", "Sí"), ("g1", "t8", "No"), ("t8", "e2"), ("t5", "t6"), ("t6", "t7"),
           ("t7", "t9"), ("t9", "e1")]))

P.append(("01_registro_vecino", "Registro de vecino (RUT + código SMS)",
          ["Vecino", "Sistema", "Servicio SMS"],
          [("s", "start", "", 0, 0), ("t1", "user", "Abrir la app y elegir Crear cuenta", 0, 1),
           ("t2", "user", "Ingresar RUT, nombre y celular", 0, 2),
           ("t3", "service", "Validar dígito verificador del RUT", 1, 3),
           ("g1", "gw", "¿RUT válido?", 1, 4),
           ("g2", "gw", "¿RUT ya inscrito?", 1, 5),
           ("t4", "service", "Informar cuenta existente y ofrecer recuperar acceso", 1, 6, 1),
           ("e1", "end", "", 1, 7, 1),
           ("t5", "service", "Enviar código de 6 dígitos (vence en 10 min)", 2, 6),
           ("t6", "user", "Ingresar el código recibido", 0, 7),
           ("g3", "gw", "¿Código correcto?", 1, 8),
           ("t7", "service", "Contar intento fallido", 1, 8, 1),
           ("g4", "gw", "¿Más de 3 intentos?", 1, 9, 1),
           ("t8", "service", "Bloquear registro por 15 minutos", 1, 10, 1), ("e2", "end", "", 1, 11, 1),
           ("t9", "user", "Aceptar términos y consentimiento de datos", 0, 9),
           ("t10", "user", "Crear contraseña", 0, 10),
           ("t11", "service", "Crear cuenta: RUT como HMAC, rol Vecino, registrar en bitácora", 1, 11),
           ("e3", "end", "Cuenta creada", 0, 12)],
          [("s", "t1"), ("t1", "t2"), ("t2", "t3"), ("t3", "g1"), ("g1", "t2", "No"),
           ("g1", "g2", "Sí"), ("g2", "t4", "Sí"), ("t4", "e1"), ("g2", "t5", "No"),
           ("t5", "t6"), ("t6", "g3"), ("g3", "t7", "No"), ("t7", "g4"), ("g4", "t8", "Sí"),
           ("t8", "e2"), ("g4", "t6", "No"), ("g3", "t9", "Sí"), ("t9", "t10"), ("t10", "t11"),
           ("t11", "e3")]))

P.append(("02_registro_dirigente", "Registro de dirigente de organización",
          ["Dirigente", "Sistema", "Secretaría Municipal"],
          [("s", "start", "", 0, 0), ("t1", "sub", "Registro de vecino", 0, 1),
           ("t2", "user", "Solicitar rol de dirigente", 0, 2),
           ("t3", "user", "Elegir organización y adjuntar certificado de directiva vigente", 0, 3),
           ("t4", "service", "Crear solicitud pendiente y notificar a Secretaría", 1, 4),
           ("t5", "user", "Revisar contra el registro municipal de organizaciones", 2, 5),
           ("g1", "gw", "¿Directiva vigente?", 2, 6),
           ("t6", "service", "Rechazar con motivo y notificar", 1, 7, 1), ("e1", "end", "", 1, 8, 1),
           ("t7", "user", "Aprobar solicitud", 2, 7),
           ("t8", "service", "Asignar rol Dirigente con su unidad vecinal", 1, 8),
           ("t9", "service", "Notificar aprobación", 1, 9),
           ("e2", "end", "Dirigente habilitado", 0, 10)],
          [("s", "t1"), ("t1", "t2"), ("t2", "t3"), ("t3", "t4"), ("t4", "t5"), ("t5", "g1"),
           ("g1", "t6", "No"), ("t6", "e1"), ("g1", "t7", "Sí", "h"), ("t7", "t8"), ("t8", "t9"),
           ("t9", "e2")]))

P.append(("03_inicio_sesion", "Inicio de sesión (doble factor para funcionarios)",
          ["Usuario", "Sistema"],
          [("s", "start", "", 0, 0), ("t1", "user", "Ingresar RUT y contraseña", 0, 1),
           ("t2", "service", "Verificar credenciales", 1, 2),
           ("g1", "gw", "¿Credenciales válidas?", 1, 3),
           ("t3", "service", "Contar intento y mostrar error genérico", 1, 3, 1),
           ("g2", "gw", "¿5 intentos fallidos?", 1, 4, 1),
           ("t4", "service", "Bloquear 15 min y avisar por SMS", 1, 4, 2), ("e1", "end", "", 1, 5, 2),
           ("g3", "gw", "¿Cuenta activa y rol vigente?", 1, 5),
           ("t5", "user", "Ver mensaje: cuenta inactiva", 0, 6), ("e2", "end", "", 0, 7),
           ("g4", "gw", "¿Rol interno?", 1, 6),
           ("t7", "service", "Enviar código de segundo factor", 1, 7, 1),
           ("t8", "user", "Ingresar código de segundo factor", 0, 8),
           ("g5", "gw", "¿Código correcto?", 1, 9, 1),
           ("t9", "service", "Cargar inicio según rol y sector", 1, 10),
           ("t10", "service", "Registrar inicio de sesión en bitácora", 1, 11),
           ("e3", "end", "", 1, 12)],
          [("s", "t1"), ("t1", "t2"), ("t2", "g1"), ("g1", "t3", "No"), ("t3", "g2"),
           ("g2", "t4", "Sí"), ("t4", "e1"), ("g2", "t1", "No"), ("g1", "g3", "Sí"),
           ("g3", "t5", "No"), ("t5", "e2"), ("g3", "g4", "Sí"), ("g4", "t7", "Sí"),
           ("t7", "t8"), ("t8", "g5"), ("g5", "t8", "No"), ("g5", "t9", "Sí"),
           ("g4", "t9", "No"), ("t9", "t10"), ("t10", "e3")]))

P.append(("04_recuperacion_acceso", "Recuperación de acceso",
          ["Usuario", "Sistema", "Servicio SMS"],
          [("s", "start", "", 0, 0), ("t1", "user", "Elegir ¿Olvidaste tu contraseña?", 0, 1),
           ("t2", "user", "Ingresar RUT", 0, 2),
           ("t3", "service", "Buscar cuenta por RUT", 1, 3),
           ("g1", "gw", "¿Cuenta activa?", 1, 4),
           ("t4", "service", "Mostrar mensaje genérico (no revela si existe)", 1, 5, 1),
           ("e1", "end", "", 1, 6, 1),
           ("t5", "service", "Enviar código al celular registrado", 2, 5),
           ("t6", "user", "Ingresar código y nueva contraseña", 0, 6),
           ("t7", "service", "Validar código, vigencia y fortaleza", 1, 7),
           ("g2", "gw", "¿Válido?", 1, 8),
           ("t8", "service", "Actualizar contraseña y cerrar otras sesiones", 1, 9),
           ("t9", "service", "Avisar por SMS del cambio", 2, 10),
           ("e2", "end", "Acceso recuperado", 0, 11)],
          [("s", "t1"), ("t1", "t2"), ("t2", "t3"), ("t3", "g1"), ("g1", "t4", "No"), ("t4", "e1"),
           ("g1", "t5", "Sí"), ("t5", "t6"), ("t6", "t7"), ("t7", "g2"), ("g2", "t6", "No"),
           ("g2", "t8", "Sí"), ("t8", "t9"), ("t9", "e2")]))

P.append(("05_cerrar_sesion", "Cerrar sesión",
          ["Usuario", "Sistema"],
          [("s", "start", "", 0, 0), ("t1", "user", "Elegir Cerrar sesión", 0, 1),
           ("s2", "starttimer", "15 min sin actividad (funcionarios)", 1, 0, 1),
           ("t2", "service", "Invalidar token y sesión", 1, 2),
           ("t3", "service", "Registrar cierre en bitácora", 1, 3),
           ("t4", "service", "Borrar datos sensibles en caché del dispositivo", 1, 4),
           ("e1", "end", "Pantalla de inicio", 0, 5)],
          [("s", "t1"), ("t1", "t2"), ("s2", "t2"), ("t2", "t3"), ("t3", "t4"), ("t4", "e1")]))

P.append(principal("06_principal_vecino", "Vecino", "Inicio de sesión",
                   "Mostrar inicio: mis casos y botón Reportar",
                   ["Reportar problema", "Consultar mis casos", "Adherir a un caso cercano",
                    "Confirmar o reabrir caso", "Ver mapa público", "Editar perfil y avisos",
                    "Ver cómo se usan mis datos", "Descargar mis datos (sin SMS)"]))
P.append(principal("07_principal_dirigente", "Dirigente", "Inicio de sesión",
                   "Mostrar inicio: casos de su unidad vecinal",
                   ["Reportar a nombre de la organización", "Ver casos de su unidad vecinal",
                    "Descargar informe PDF de la unidad", "Ver mapa de la unidad vecinal",
                    "Mis reportes como vecino"]))
P.append(principal("08_principal_inspector", "Inspector", "Inicio de sesión con segundo factor",
                   "Mostrar casos asignados y revisitas del día",
                   ["Ver casos asignados en mapa y ruta", "Verificación en terreno",
                    "Revisitas del día (reabrir o vincular)", "Crear caso de oficio (motivo y prioridad)",
                    "Sincronizar pendientes sin conexión"]))
P.append(principal("09_principal_supervisor", "Supervisor", "Inicio de sesión con segundo factor",
                   "Mostrar panel del equipo y casos vencidos",
                   ["Bandeja de casos sin asignar", "Asignar o reasignar caso",
                    "Derivar a unidad ejecutora", "Auditar evidencias al azar",
                    "Panel del equipo y vencidos", "Exportación de datos"]))
P.append(principal("10_principal_directivo", "Directivo", "Inicio de sesión con segundo factor",
                   "Mostrar panel comunal de indicadores",
                   ["Panel comunal de indicadores", "Mapa de calor por categoría",
                    "Comparar sectores y periodos", "Exportación de datos", "Descargar informe PDF"]))
P.append(principal("11_principal_administrador", "Administrador", "Inicio de sesión con segundo factor",
                   "Mostrar panel de administración",
                   ["CRUD Usuario y rol", "CRUD Categoría", "CRUD Sector", "CRUD Unidad municipal",
                    "CRUD Organización", "Revisar bitácora", "Exportación de datos"]))
P.append(principal("12_principal_auditor", "Auditor", "Inicio de sesión con segundo factor",
                   "Mostrar bitácora (solo lectura)",
                   ["Consultar bitácora por usuario o caso", "Ver accesos a datos personales",
                    "Revisar exportaciones realizadas", "Exportar bitácora"]))

P.append(crud("13_crud_usuario_rol", "Usuario y rol",
              "RUT, nombre, celular, rol y sector",
              "Validar RUT único, rol permitido y sector",
              "¿Tiene casos abiertos asignados?",
              "Impedir: reasignar sus casos antes de desactivar"))
P.append(crud("14_crud_categoria", "Categoría",
              "nombre, plazo, revisitas y unidad responsable",
              "Validar nombre único y plazos mayores a cero",
              "¿Tiene casos abiertos?",
              "Impedir: cerrar o recategorizar los casos antes"))
P.append(crud("15_crud_sector", "Sector",
              "nombre, tipo y polígono dibujado en el mapa",
              "Validar polígono cerrado, dentro de la comuna y sin traslape",
              "¿Tiene casos o funcionarios asignados?",
              "Impedir: reasignar casos y funcionarios antes"))
P.append(crud("16_crud_unidad_municipal", "Unidad municipal",
              "nombre y jefatura",
              "Validar nombre único",
              "¿Es responsable de alguna categoría?",
              "Impedir: cambiar la unidad responsable antes"))
P.append(crud("17_crud_organizacion", "Organización",
              "nombre, tipo, n° de registro y unidad vecinal",
              "Validar n° de registro municipal único",
              "¿Tiene dirigentes activos?",
              "Impedir: revocar los roles de dirigente antes"))

P.append(("18_exportacion_datos", "Exportación de datos",
          ["Usuario interno", "Sistema", "Tareas en segundo plano"],
          [("s", "start", "", 0, 0),
           ("t1", "user", "Elegir conjunto de datos, filtros y formato", 0, 1),
           ("t2", "user", "Elegir nivel: público, interno o restringido", 0, 2),
           ("t3", "service", "Verificar permiso del rol para ese nivel", 1, 3),
           ("g1", "gw", "¿Permitido?", 1, 4),
           ("t4", "service", "Denegar y registrar el intento", 1, 5, 1), ("e1", "end", "", 1, 6, 1),
           ("g2", "gw", "¿Nivel restringido?", 1, 5),
           ("t5", "user", "Declarar el motivo de la exportación", 0, 6),
           ("t6", "service", "Registrar exportación en bitácora con ID (EXP-…)", 1, 7),
           ("t7", "service", "Generar archivo: omitir columnas no permitidas y anonimizar coordenadas e IDs", 2, 8),
           ("t8", "service", "Entregar enlace de descarga temporal", 1, 9),
           ("t9", "service", "Confirmar: ID, columnas incluidas, anonimizadas y omitidas, registro de bitácora", 1, 10),
           ("g3", "gw", "¿Nueva exportación?", 0, 11),
           ("e2", "end", "Archivo descargado", 0, 12)],
          [("s", "t1"), ("t1", "t2"), ("t2", "t3"), ("t3", "g1"), ("g1", "t4", "No"), ("t4", "e1"),
           ("g1", "g2", "Sí"), ("g2", "t5", "Sí"), ("g2", "t6", "No", "h"), ("t5", "t6"),
           ("t6", "t7"), ("t7", "t8"), ("t8", "t9"), ("t9", "g3"), ("g3", "t1", "Sí"), ("g3", "e2", "No", "h")]))

P.append(("19_ciclo_del_caso", "Ciclo del caso (proceso propuesto)",
          ["Vecino", "Sistema", "Inspector", "Supervisor", "Unidad municipal"],
          [("s", "start", "", 0, 0), ("t1", "sub", "Reportar problema", 0, 1),
           ("t2", "service", "Asignar por sector y enviar alerta", 1, 2),
           ("t3", "sub", "Verificación en terreno", 2, 3),
           ("g1", "gw", "¿Corresponde?", 2, 4),
           ("t4", "service", "Cerrar como No procede (motivo) y avisar al vecino", 1, 5), ("e1", "end", "", 1, 6),
           ("t5", "user", "Derivar a unidad ejecutora", 3, 5),
           ("g4", "gw", "¿La unidad recibe el caso?", 4, 6),
           ("t11", "user", "Revisar devolución (motivo en el historial) y reasignar", 3, 6, 1),
           ("t6", "user", "Ejecutar y subir fotos del después + comentario", 4, 7),
           ("t12", "user", "Revisar evidencia (Por validar)", 4, 8),
           ("g5", "gw", "¿Evidencia aprobada?", 4, 9),
           ("t8", "service", "Marcar Resuelto, avisar al vecino y programar revisitas", 1, 10),
           ("t9", "user", "Confirmar o reabrir (7 días)", 0, 11),
           ("g3", "gw", "¿Confirma?", 0, 12),
           ("t14", "service", "Reabrir: conserva el historial y agrega el evento", 1, 12, 1),
           ("t10", "service", "Cerrar caso (también si pasan 7 días sin respuesta)", 1, 13),
           ("e2", "end", "Caso cerrado", 1, 14)],
          [("s", "t1"), ("t1", "t2"), ("t2", "t3"), ("t3", "g1"), ("g1", "t4", "No"), ("t4", "e1"),
           ("g1", "t5", "Sí"), ("t5", "g4"), ("g4", "t11", "No: motivo obligatorio"), ("t11", "t5"),
           ("g4", "t6", "Sí", "h"), ("t6", "t12"), ("t12", "g5"),
           ("g5", "t6", "No: foto o ubicación"), ("g5", "t8", "Sí"), ("t8", "t9"), ("t9", "g3"),
           ("g3", "t10", "Sí", "h"), ("g3", "t14", "No"), ("t14", "t3"), ("t10", "e2")]))

P.append(("20_reportar_problema", "Reportar problema (fotos, GPS, hora, duplicados y urgencias)",
          ["Vecino", "App del vecino", "Sistema"],
          [("s", "start", "", 0, 0), ("t1", "user", "Tocar Reportar", 0, 1),
           ("t2", "service", "Abrir cámara (sin galería) y pedir GPS", 1, 2),
           ("g1", "gw", "¿Precisión GPS ≤ 50 m?", 1, 3),
           ("t3", "service", "Pedir esperar o salir a cielo abierto", 1, 4, 1),
           ("t4", "user", "Tomar 1 a 3 fotos (general y detalle)", 0, 4),
           ("t5", "service", "Sellar hora, coordenadas y hash de cada foto", 1, 5),
           ("t6", "user", "Buscar el problema con sus palabras o elegir Otro", 0, 6),
           ("g5", "gw", "¿Riesgo para personas?", 1, 7),
           ("t15", "service", "Mostrar a quién llamar y marcar como urgente", 1, 8, 1),
           ("t16", "service", "Buscar casos abiertos de la misma categoría a 30 m", 2, 8),
           ("g6", "gw", "¿Hay caso cercano?", 2, 9),
           ("g7", "gw", "¿El vecino dice que es el mismo?", 0, 10),
           ("t12", "service", "Sumar adhesión (no gasta el límite diario)", 2, 11, 1), ("e2", "end", "", 2, 12, 1),
           ("g2", "gw", "¿Hay conexión?", 1, 11),
           ("t7", "service", "Guardar en cola local cifrada", 1, 12, 1),
           ("i1", "msg", "Conexión recuperada", 1, 13, 1),
           ("t8", "service", "Enviar reporte", 1, 14),
           ("t9", "service", "Validar hora, comuna, límite diario y restricciones", 2, 15),
           ("g3", "gw", "¿Datos válidos?", 2, 16),
           ("t10", "service", "Rechazar e informar el motivo", 2, 17, 2), ("e1", "end", "", 2, 18, 2),
           ("g8", "gw", "¿Urgente?", 2, 17),
           ("t18", "service", "Alertar a central de turno y supervisor", 2, 18, 1),
           ("t13", "service", "Crear caso con folio (fotos privadas)", 2, 19),
           ("t14", "service", "Notificar folio y próximo paso al vecino", 2, 20),
           ("e3", "end", "Caso ingresado", 0, 21)],
          [("s", "t1"), ("t1", "t2"), ("t2", "g1"), ("g1", "t3", "No"), ("t3", "t2"),
           ("g1", "t4", "Sí"), ("t4", "t5"), ("t5", "t6"), ("t6", "g5"),
           ("g5", "t15", "Sí"), ("t15", "g2"), ("g5", "t16", "No"), ("t16", "g6"),
           ("g6", "g7", "Sí"), ("g6", "g2", "No"), ("g7", "t12", "Sí"), ("t12", "e2"), ("g7", "g2", "No"),
           ("g2", "t7", "No"), ("t7", "i1"), ("i1", "t8"), ("g2", "t8", "Sí"), ("t8", "t9"), ("t9", "g3"),
           ("g3", "t10", "No"), ("t10", "e1"), ("g3", "g8", "Sí"), ("g8", "t18", "Sí"), ("t18", "t13"),
           ("g8", "t13", "No"), ("t13", "t14"), ("t14", "e3")]))

P.append(("21_verificacion_terreno", "Verificación en terreno (check-in del inspector)",
          ["Inspector", "App de terreno", "Sistema"],
          [("s", "startmsg", "Alerta de caso asignado", 0, 0),
           ("t1", "user", "Abrir caso y ver ruta", 0, 1),
           ("t2", "user", "Marcar Voy en camino", 0, 2),
           ("t3", "service", "Cambiar estado a En verificación", 2, 3),
           ("t4", "user", "Llegar y tomar foto de check-in", 0, 4),
           ("t5", "service", "Validar distancia al punto (≤ 100 m), precisión y GPS simulado", 1, 5),
           ("g1", "gw", "¿Resultado de la validación?", 1, 6),
           ("t13", "user", "Precisión dudosa: guardar con advertencia para el supervisor", 0, 7, 1),
           ("t6", "service", "GPS simulado o lejos: bloquear y explicar el motivo", 1, 7, 1),
           ("t7", "user", "Registrar informe y nivel de gravedad", 0, 7),
           ("g2", "gw", "¿Corresponde?", 0, 8),
           ("t8", "user", "Escribir observación de No procede (obligatoria)", 0, 9, 1),
           ("t9", "user", "Sugerir unidad ejecutora", 0, 9),
           ("g3", "gw", "¿Hay conexión?", 1, 10),
           ("t10", "service", "Guardar en cola local cifrada y mostrar pendientes", 1, 11, 1),
           ("i1", "msg", "Conexión recuperada", 1, 12, 1),
           ("t11", "service", "Sincronizar evidencia e informe (conflicto: avisar y conservar ambos)", 2, 13),
           ("t12", "service", "Cambiar estado y avisar al supervisor", 2, 14),
           ("e1", "end", "", 2, 15)],
          [("s", "t1"), ("t1", "t2"), ("t2", "t3"), ("t3", "t4"), ("t4", "t5"), ("t5", "g1"),
           ("g1", "t6", "Rechazada"), ("t6", "t4"), ("g1", "t7", "Correcta"), ("g1", "t13", "Dudosa"),
           ("t13", "t7"), ("t7", "g2"),
           ("g2", "t8", "No"), ("g2", "t9", "Sí"), ("t8", "g3"), ("t9", "g3"),
           ("g3", "t10", "No"), ("t10", "i1"), ("i1", "t11"), ("g3", "t11", "Sí"),
           ("t11", "t12"), ("t12", "e1")]))

P.append(("22_ingreso_meson", "Ingreso por mesón OIRS o teléfono",
          ["Vecino", "Funcionario OIRS", "Sistema"],
          [("s", "startmsg", "Vecino llega o llama", 0, 0),
           ("t1", "user", "Contar el problema y dar su RUT", 0, 1),
           ("t2", "user", "Buscar el RUT", 1, 2),
           ("g1", "gw", "¿Tiene cuenta?", 1, 3),
           ("t3", "user", "Registrar vecino sin app y medio de aviso", 1, 4, 1),
           ("t4", "user", "Ubicar la dirección en el mapa", 1, 5),
           ("t5", "user", "Elegir el problema y adjuntar documento opcional", 1, 6),
           ("t6", "service", "Revisar casos cercanos y límite del RUT", 2, 7),
           ("g2", "gw", "¿Caso cercano igual?", 2, 8),
           ("t7", "user", "Sumar al vecino al caso existente", 1, 9, 1), ("e1", "end", "", 1, 10, 1),
           ("t8", "service", "Crear caso con origen PRESENCIAL o TELEFONO", 2, 9),
           ("t9", "service", "Asignar inspector: verificación en terreno obligatoria", 2, 10),
           ("t10", "user", "Entregar comprobante con folio", 1, 11),
           ("e2", "end", "Vecino con folio", 0, 12)],
          [("s", "t1"), ("t1", "t2"), ("t2", "g1"), ("g1", "t3", "No"), ("t3", "t4"), ("g1", "t4", "Sí"),
           ("t4", "t5"), ("t5", "t6"), ("t6", "g2"), ("g2", "t7", "Sí"), ("t7", "e1"), ("g2", "t8", "No"),
           ("t8", "t9"), ("t9", "t10"), ("t10", "e2")]))

P.append(("23_ejecucion_contratista", "Ejecución por empresa contratista con visto bueno",
          ["Unidad municipal", "Empresa contratista", "Sistema"],
          [("s", "startmsg", "Caso derivado a la unidad", 0, 0),
           ("t1", "user", "Crear orden de trabajo para el contrato", 0, 1),
           ("t2", "service", "Avisar a la empresa (sin datos del vecino)", 2, 2),
           ("g0", "gw", "¿Puede ejecutar?", 1, 3),
           ("ti", "user", "Informar impedimento con motivo", 1, 4, 1),
           ("tp", "service", "Dejar En pausa y suspender el plazo", 2, 5, 1),
           ("tn", "user", "Fijar nuevo plazo", 0, 6, 1),
           ("t3", "user", "Ejecutar el trabajo", 1, 4),
           ("t4", "user", "Subir 1 a 4 fotos del después + comentario obligatorio", 1, 5),
           ("t5", "service", "Validar distancia ≤ 30 m y GPS real; queda Por validar", 2, 6),
           ("t6", "user", "Revisar las fotos (visto bueno)", 0, 7),
           ("g1", "gw", "¿Aprobada?", 0, 8),
           ("t7", "service", "Devolver con motivo: foto o ubicación (queda en el historial)", 1, 9, 1),
           ("t8", "service", "Marcar Resuelto, avisar al vecino y programar revisita", 2, 9),
           ("e1", "end", "", 2, 10)],
          [("s", "t1"), ("t1", "t2"), ("t2", "g0"), ("g0", "t3", "Sí"), ("g0", "ti", "No"), ("ti", "tp"),
           ("tp", "tn"), ("tn", "t3"), ("t3", "t4"), ("t4", "t5"), ("t5", "t6"), ("t6", "g1"),
           ("g1", "t7", "No"), ("t7", "t3"), ("g1", "t8", "Sí"), ("t8", "e1")]))

P.append(("24_aviso_urgente", "Aviso urgente (riesgo para personas)",
          ["Vecino", "Sistema", "Central municipal de turno", "Unidad ejecutora"],
          [("s", "start", "", 0, 0),
           ("t1", "user", "Escribir o elegir una situación de riesgo", 0, 1),
           ("t2", "service", "Mostrar a quién llamar: 132, 133, empresa eléctrica o de gas", 1, 2),
           ("g1", "gw", "¿Avisa también al municipio?", 0, 3),
           ("e1", "end", "", 0, 4, 1),
           ("t3", "service", "Crear caso crítico sin esperar verificación", 1, 4),
           ("t4", "service", "Alertar por SMS, llamada y push; escalar a jefatura si nadie lo toma en 10 min", 1, 5),
           ("t5", "user", "Tomar el caso y despachar equipo", 2, 6),
           ("t6", "user", "Asegurar el lugar y coordinar con emergencias", 3, 7),
           ("t7", "user", "Verificar y registrar evidencia en paralelo", 3, 8),
           ("t8", "service", "Avisar al vecino cada avance", 1, 9),
           ("e2", "end", "", 1, 10)],
          [("s", "t1"), ("t1", "t2"), ("t2", "g1"), ("g1", "e1", "No"), ("g1", "t3", "Sí"), ("t3", "t4"),
           ("t4", "t5"), ("t5", "t6"), ("t6", "t7"), ("t7", "t8"), ("t8", "e2")]))

P.append(("25_derechos_datos", "Derechos sobre datos personales (Ley 21.719)",
          ["Vecino", "Sistema", "Encargado de datos"],
          [("s", "start", "", 0, 0),
           ("t1", "user", "Pedir acceso, rectificación o supresión", 0, 1),
           ("t2", "service", "Verificar identidad: sesión iniciada (SMS solo si viene por mesón)", 1, 2),
           ("g1", "gw", "¿Supresión?", 1, 3),
           ("t3", "service", "Dar folio; entregar copia (descarga o correo verificado) o corregir", 1, 4, 1),
           ("t4", "user", "Revisar casos abiertos y obligaciones legales", 2, 4),
           ("t5", "service", "Anonimizar: borrar nombre, RUT y celular; nuevo HMAC aleatorio", 1, 5),
           ("t6", "service", "Borrar fotos privadas del vecino en casos cerrados", 1, 6),
           ("t7", "service", "Registrar en bitácora sin datos personales", 1, 7),
           ("t8", "service", "Responder al vecino dentro de 30 días", 1, 8),
           ("e1", "end", "", 0, 9)],
          [("s", "t1"), ("t1", "t2"), ("t2", "g1"), ("g1", "t3", "No"), ("t3", "t8"), ("g1", "t4", "Sí"),
           ("t4", "t5"), ("t5", "t6"), ("t6", "t7"), ("t7", "t8"), ("t8", "e1")]))

P.append(("26_revisita_reapertura", "Revisita: confirmar, reabrir o crear caso vinculado",
          ["Inspector", "App de terreno", "Sistema"],
          [("s", "starttimer", "Revisita a 7 y 30 días", 0, 0),
           ("t1", "user", "Volver al lugar y tomar foto", 0, 1),
           ("t2", "service", "Validar ubicación y hora de la foto", 1, 2),
           ("g1", "gw", "¿Sigue resuelto?", 0, 3),
           ("t3", "service", "Registrar revisita Resuelta", 2, 4), ("e1", "end", "", 2, 5),
           ("t4", "user", "Escribir observación (obligatoria)", 0, 4, 1),
           ("g2", "gw", "¿Es el mismo problema?", 0, 6, 1),
           ("t5", "service", "Reabrir el mismo caso: conserva historial", 2, 7, 1),
           ("t6", "service", "Crear caso nuevo vinculado (folio nuevo)", 2, 7, 2),
           ("t7", "service", "Avisar al supervisor y al vecino", 2, 8, 1),
           ("e2", "end", "", 2, 9, 1)],
          [("s", "t1"), ("t1", "t2"), ("t2", "g1"), ("g1", "t3", "Sí"), ("t3", "e1"), ("g1", "t4", "No"),
           ("t4", "g2"), ("g2", "t5", "Sí"), ("g2", "t6", "No"), ("t5", "t7"), ("t6", "t7"), ("t7", "e2")]))

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "index.json"), "w", encoding="utf-8") as idx:
        items = []
        for pid, title, lanes, nodes, flows in P:
            xml = build("p" + pid.split("_")[0], title, lanes, nodes, flows)
            with open(os.path.join(here, pid + ".bpmn"), "w", encoding="utf-8") as fh:
                fh.write(xml)
            items.append('{"file":"%s.bpmn","title":"%s"}' % (pid, title.replace('"', '\\"')))
        idx.write("[\n" + ",\n".join(items) + "\n]\n")
    print(len(P), "procesos generados")
    import _bpmn_svg
    _bpmn_svg.build(here)
    print("SVG insertados en index.html y procesos.js actualizado")
