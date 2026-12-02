"""Sabillón 3D · © 2026 Andrés Sabillón · CC BY 4.0

Generador paramétrico de teléfonos en Blender (bpy). Diseños 3D de Andrés Sabillón.

Uso: python3 fabrica.py <salida_dir> [slug ...]
Unidades: milímetros en el diseño; se exporta en metros (glTF). Frente = +Z, dorso = -Z.
Las coordenadas de la cámara se dan vistas desde el dorso: x desde el borde izquierdo, y desde el borde superior.
"""
import sys, os, math, json
import bpy, bmesh
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modelos import MODELOS

MM = 0.001


# ------------------------------------------------------------------ utilidades
def limpiar():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(nombre, color, metal=0.0, rugosidad=0.4, barniz=0.0, alfa=1.0):
    if nombre in bpy.data.materials:
        return bpy.data.materials[nombre]
    m = bpy.data.materials.new(nombre)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    c = tuple(int(color[i:i + 2], 16) / 255 for i in (0, 2, 4))
    lin = tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c)
    p.inputs["Base Color"].default_value = (*lin, 1)
    p.inputs["Metallic"].default_value = metal
    p.inputs["Roughness"].default_value = rugosidad
    if barniz:
        p.inputs["Coat Weight"].default_value = barniz
        p.inputs["Coat Roughness"].default_value = 0.03
    if alfa < 1:
        p.inputs["Alpha"].default_value = alfa
        try:
            m.surface_render_method = "BLENDED"
        except Exception:
            m.blend_method = "BLEND"
    return m


def torno(nombre, perfil, segs=72):
    """sólido de revolución: perfil = [(radio, z), ...] de afuera hacia el centro"""
    me = bpy.data.meshes.new(nombre)
    bm = bmesh.new()
    anillos = []
    for r, z in perfil:
        fila = []
        for i in range(segs):
            a = 2 * math.pi * i / segs
            fila.append(bm.verts.new((r * math.cos(a), r * math.sin(a), z)))
        anillos.append(fila)
    for a, b in zip(anillos, anillos[1:]):
        for i in range(segs):
            j = (i + 1) % segs
            bm.faces.new((a[i], a[j], b[j], b[i]))
    if perfil[-1][0] > 1e-6:
        bm.faces.new(list(anillos[-1]))
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(nombre, me)
    bpy.context.collection.objects.link(ob)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def contorno(w, h, r, n=14):
    """puntos de un rectángulo redondeado centrado (antihorario)"""
    r = min(r, w / 2, h / 2)
    pts = []
    for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def prisma(nombre, w, h, d, r, borde=0.0, segs_borde=5, n=16, borde_frente=None):
    """prisma de planta redondeada, con los cantos de las caras plana redondeados (borde)"""
    me = bpy.data.meshes.new(nombre)
    bm = bmesh.new()
    pts = contorno(w, h, r, n)
    abajo = [bm.verts.new((x, y, -d / 2)) for x, y in pts]
    arriba = [bm.verts.new((x, y, d / 2)) for x, y in pts]
    bm.faces.new(list(reversed(abajo)))
    bm.faces.new(arriba)
    k = len(pts)
    for i in range(k):
        bm.faces.new((abajo[i], abajo[(i + 1) % k], arriba[(i + 1) % k], arriba[i]))
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(nombre, me)
    bpy.context.collection.objects.link(ob)
    if borde > 0:
        md = ob.modifiers.new("canto", "BEVEL")
        md.width = min(borde, d / 2 - 1e-4)
        md.segments = segs_borde
        md.limit_method = "ANGLE"
        md.angle_limit = math.radians(50)
        md.profile = 0.5
        aplicar(ob)
    return ob


def aro_plano(nombre, w, h, r, ancho, n=20):
    """franja con forma de rectángulo redondeado (la junta entre el vidrio y el marco)"""
    me = bpy.data.meshes.new(nombre)
    bm = bmesh.new()
    ext = [bm.verts.new((x, y, 0)) for x, y in contorno(w, h, r, n)]
    inn = [bm.verts.new((x, y, 0)) for x, y in contorno(w - 2 * ancho, h - 2 * ancho, max(r - ancho, 0.1), n)]
    k = len(ext)
    for i in range(k):
        bm.faces.new((ext[i], ext[(i + 1) % k], inn[(i + 1) % k], inn[i]))
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(nombre, me)
    bpy.context.collection.objects.link(ob)
    return ob


def cilindro(nombre, r, d, verts=64, borde=0.0):
    me = bpy.data.meshes.new(nombre)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts, radius1=r, radius2=r, depth=d)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(nombre, me)
    bpy.context.collection.objects.link(ob)
    if borde > 0:
        md = ob.modifiers.new("canto", "BEVEL")
        md.width = min(borde, d / 2 - 1e-4, r / 3)
        md.segments = 3
        md.limit_method = "ANGLE"
        md.angle_limit = math.radians(50)
        aplicar(ob)
    return ob


def aplicar(ob):
    bpy.context.view_layer.objects.active = ob
    for md in list(ob.modifiers):
        bpy.ops.object.modifier_apply(modifier=md.name)


def suave(ob, angulo=35):
    for p in ob.data.polygons:
        p.use_smooth = True
    try:
        ob.data.set_sharp_from_angle(angle=math.radians(angulo))
    except Exception:
        pass


def asignar_por_normal(ob, frente, dorso, lados, umbral=0.6):
    ob.data.materials.clear()
    for m in (frente, dorso, lados):
        ob.data.materials.append(m)
    for p in ob.data.polygons:
        p.material_index = 0 if p.normal.z > umbral else 1 if p.normal.z < -umbral else 2


def un_mat(ob, m):
    ob.data.materials.clear()
    ob.data.materials.append(m)


def mover(ob, x, y, z):
    ob.location = (x, y, z)


# ------------------------------------------------------------------ piezas
class Telefono:
    def __init__(self, s):
        self.s = s
        self.W, self.H, self.D = s["dim"]
        c = s["color"]
        self.M = {
            "Cuerpo": mat("Cuerpo", c["cuerpo"], s.get("metal_dorso", 0.0), s.get("rug_dorso", 0.32), barniz=1.0 if s.get("rug_dorso", 0.32) < 0.2 else 0.0),
            "Marco": mat("Marco", c.get("marco", c["cuerpo"]), s.get("metal_marco", 1.0), s.get("rug_marco", 0.28)),
            "Isla": mat("Isla", c.get("isla", c["cuerpo"]), s.get("metal_isla", 0.0), s.get("rug_isla", 0.14), barniz=1.0 if s.get("rug_isla", 0.14) < 0.2 else 0.0),
            "Anillo": mat("Anillo", c.get("anillo", c.get("marco", c["cuerpo"])), 1.0, 0.22),
            "Lente": mat("Lente", "05060a", 0.0, 0.02, alfa=0.6),
            "Barril": mat("Barril", "060607", 0.0, 0.7),
            "AroOptico": mat("AroOptico", "3a3c44", 1.0, 0.25),
            "Optica": mat("Optica", "15162a", 0.6, 0.05),
            "Antena": mat("Antena", c.get("marco", c["cuerpo"]), 0.6, 0.5),
            "Rejilla": mat("Rejilla", "050505", 0.0, 0.8),
            "Vidrio": mat("Vidrio", c["cuerpo"], 0.0, 0.55),
            "Junta": mat("Junta", "0a0a0b", 0.0, 0.6),
            "Contacto": mat("Contacto", "8a8a8c", 1.0, 0.35),
            "Destello": mat("Destello", "efe6cf", 0.0, 0.35),
            "Sensor": mat("Sensor", "121316", 0.2, 0.3),
            "Pantalla": mat("Pantalla", "030304", 0.0, 0.05),
            "Display": mat("Display", "06080d", 0.0, 0.03),
            "Negro": mat("Negro", "000000", 0.0, 0.55),
            "Puerto": mat("Puerto", "0b0b0c", 0.3, 0.5),
        }
        self.zb = -self.D / 2  # superficie del dorso

    def xy(self, x, y):
        """coordenadas vistas desde el dorso (mm desde el borde izq. y el sup.) → modelo"""
        return self.W / 2 - x, self.H / 2 - y

    def cuerpo(self):
        s = self.s
        b = prisma("cuerpo", self.W, self.H, self.D, s["radio"], borde=s.get("canto", self.D * 0.38), segs_borde=s.get("segs_canto", 6), n=20)
        asignar_por_normal(b, self.M["Pantalla"], self.M["Cuerpo"], self.M["Marco"], umbral=s.get("umbral_cara", 0.92))
        suave(b, 40)
        # pantalla encendida-apagada (área visible) apenas por encima del vidrio
        bz = s.get("bisel", 1.6)
        dw, dh = self.W - 2 * bz, self.H - 2 * bz - s.get("bisel_extra", 0)
        dp = prisma("display", dw, dh, 0.02, max(s["radio"] - bz, 1))
        un_mat(dp, self.M["Display"])
        mover(dp, 0, s.get("display_dy", 0), self.D / 2 + 0.005)
        # juntas finas donde el vidrio de adelante y el de atrás se encuentran con el marco
        canto = s.get("canto", self.D * 0.38)
        for zz, nombre in ((self.D / 2 + 0.004, "junta_frente"), (-self.D / 2 - 0.004, "junta_dorso")):
            j = aro_plano(nombre, self.W - 2 * canto + 0.3, self.H - 2 * canto + 0.3, max(s["radio"] - canto, 1), 0.16)
            un_mat(j, self.M["Junta"]); mover(j, 0, 0, zz)
            if zz < 0:
                j.rotation_euler = (math.pi, 0, 0)
        self.frente_extra()

    def frente_extra(self):
        s = self.s
        corte = s.get("corte", "isla")
        top = self.H / 2 - s.get("bisel", 1.6)
        z = self.D / 2 + 0.03
        if corte == "isla":  # Dynamic Island
            o = prisma("isla_dinamica", 20.0, 6.0, 0.02, 3.0); un_mat(o, self.M["Negro"]); mover(o, 0, top - 4.6, z)
            self.camarita(5.2, top - 4.6, z + 0.012, 1.25)
        elif corte == "muesca":
            o = prisma("muesca", 30.0, 6.6, 0.02, 3.0); un_mat(o, self.M["Negro"]); mover(o, 0, top - 1.6, z)
            p = prisma("auricular", 9.0, 0.9, 0.02, 0.45); un_mat(p, self.M["Rejilla"]); mover(p, 0, top - 0.9, z + 0.01)
            self.camarita(7.5, top - 1.6, z + 0.012, 1.2)
        elif corte == "punto":
            o = cilindro("camara_frontal", 1.6, 0.02, 40); un_mat(o, self.M["Negro"]); mover(o, 0, top - 4.4, z)
            self.camarita(0, top - 4.4, z + 0.012, 1.05)
            p = prisma("auricular", 11.0, 0.6, 0.02, 0.3); un_mat(p, self.M["Rejilla"]); mover(p, 0, self.H / 2 - 0.55, z - 0.02)
        elif corte == "gota":
            o = cilindro("gota", 2.6, 0.02, 40); un_mat(o, self.M["Negro"]); mover(o, 0, top - 1.2, z)
            self.camarita(0, top - 1.2, z + 0.012, 1.0)
        elif corte == "biseles":  # SE: botón de inicio
            o = cilindro("boton_inicio", 5.5, 0.02, 64); un_mat(o, self.M["Pantalla"]); mover(o, 0, -self.H / 2 + 10.5, z)
            a = cilindro("aro_inicio", 5.9, 0.015, 64); un_mat(a, self.M["Marco"]); mover(a, 0, -self.H / 2 + 10.5, z - 0.005)
            p = prisma("parlante", 10.0, 1.2, 0.02, 0.6); un_mat(p, self.M["Negro"]); mover(p, 0, self.H / 2 - 9.5, z)
            c = cilindro("camara_frontal", 1.3, 0.02, 32); un_mat(c, self.M["Negro"]); mover(c, -9.0, self.H / 2 - 9.5, z)

    def camarita(self, x, y, z, r):
        """lente de la cámara frontal: aro oscuro y óptica con reflejo"""
        a = cilindro("frontal_aro", r, 0.01, 40); un_mat(a, self.M["AroOptico"]); mover(a, x, y, z)
        b = cilindro("frontal_lente", r * 0.62, 0.01, 40); un_mat(b, self.M["Optica"]); mover(b, x, y, z + 0.006)
        c = cilindro("frontal_pupila", r * 0.22, 0.01, 24); un_mat(c, self.M["Barril"]); mover(c, x, y, z + 0.012)

    def isla(self):
        s = self.s
        i = s.get("isla")
        if not i:
            return 0.0
        alto = i.get("alto", 1.2)
        x0, y0, w, h = i["x"], i["y"], i["w"], i["h"]
        cx, cy = self.xy(x0 + w / 2, y0 + h / 2)
        o = prisma("isla_camara", w, h, alto * 2, i.get("r", min(w, h) / 2), borde=i.get("canto", alto * 0.9), segs_borde=5, n=20)
        un_mat(o, self.M["Marco" if i.get("material") == "marco" else "Cuerpo" if i.get("material") == "cuerpo" else "Isla"])
        suave(o, 40)
        mover(o, cx, cy, self.zb)
        return alto

    def lente(self, x, y, d, base, prot=1.0):
        """anillo metálico biselado, vidrio de zafiro apenas abombado y la óptica que se ve a través"""
        cx, cy = self.xy(x, y)
        R = d / 2
        ch = min(0.35, prot * 0.3)
        ri = R * 0.86
        # z negativo = hacia afuera del dorso; el torno crece en +z, así que se arma y se da vuelta
        aro = torno("anillo", [(R, -0.05), (R, prot - ch), (R - ch * 0.8, prot), (ri + 0.12, prot), (ri, prot - 0.18), (ri, prot - 1.2), (ri - 0.01, prot - 1.2)])
        un_mat(aro, self.M["Anillo"]); aro.rotation_euler = (math.pi, 0, 0); mover(aro, cx, cy, base)
        fondo = prot - 1.15
        barril = torno("barril", [(ri, fondo), (ri * 0.74, fondo + 0.02), (ri * 0.74, fondo + 0.25), (ri * 0.62, fondo + 0.3), (0, fondo + 0.3)])
        un_mat(barril, self.M["Barril"]); barril.rotation_euler = (math.pi, 0, 0); mover(barril, cx, cy, base)
        aro_opt = torno("aro_optico", [(ri * 0.72, fondo + 0.26), (ri * 0.66, fondo + 0.4), (ri * 0.58, fondo + 0.4), (ri * 0.55, fondo + 0.31)])
        un_mat(aro_opt, self.M["AroOptico"]); aro_opt.rotation_euler = (math.pi, 0, 0); mover(aro_opt, cx, cy, base)
        perfil_opt = [(ri * 0.55, fondo + 0.31)] + [(ri * 0.55 * math.cos(t), fondo + 0.31 + 0.32 * math.sin(t)) for t in [k * math.pi / 2 / 8 for k in range(1, 9)]]
        opt = torno("optica", perfil_opt); un_mat(opt, self.M["Optica"]); opt.rotation_euler = (math.pi, 0, 0); mover(opt, cx, cy, base)
        pup = torno("pupila", [(ri * 0.17, fondo + 0.66), (0, fondo + 0.66)]); un_mat(pup, self.M["Barril"]); pup.rotation_euler = (math.pi, 0, 0); mover(pup, cx, cy, base)
        domo = [(ri, prot - 0.2)] + [(ri * math.cos(t), prot - 0.2 + 0.14 * math.sin(t)) for t in [k * math.pi / 2 / 10 for k in range(1, 11)]]
        vid = torno("vidrio", domo); un_mat(vid, self.M["Lente"]); vid.rotation_euler = (math.pi, 0, 0); mover(vid, cx, cy, base)

    def disco(self, nombre, x, y, d, base, material, alto=0.25):
        cx, cy = self.xy(x, y)
        R = d / 2
        aro = torno(nombre + "_aro", [(R, -0.05), (R, alto), (R * 0.82, alto), (R * 0.82, alto - 0.06)])
        un_mat(aro, self.M["Anillo"]); aro.rotation_euler = (math.pi, 0, 0); mover(aro, cx, cy, base)
        cara = torno(nombre, [(R * 0.82, alto - 0.06)] + [(R * 0.82 * (1 - k / 6), alto - 0.06 + 0.05 * math.sin(math.pi * k / 12)) for k in range(1, 7)])
        un_mat(cara, self.M[material]); cara.rotation_euler = (math.pi, 0, 0); mover(cara, cx, cy, base)

    def camaras(self, alto_isla):
        s = self.s
        base_isla = self.zb - alto_isla
        for l in s.get("lentes", []):
            x, y, d = l[:3]
            sobre_isla = l[3] if len(l) > 3 else bool(alto_isla)
            prot = s.get("prot_lente", 1.0)
            self.lente(x, y, d, base_isla if sobre_isla else self.zb, prot)
        for f in s.get("destello", []):
            x, y, d = f[:3]
            self.disco("destello", x, y, d, base_isla if alto_isla else self.zb, "Destello", 0.12)
        for f in s.get("sensores", []):
            x, y, d = f[:3]
            self.disco("sensor", x, y, d, base_isla if alto_isla else self.zb, "Sensor", 0.12)

    def botones(self):
        s = self.s
        for lado, y, largo in s.get("botones", []):  # lado: "der"/"izq" vistos de frente; y desde arriba (mm)
            x = self.W / 2 if lado == "der" else -self.W / 2
            yy = self.H / 2 - y - largo / 2
            # medidas reales: los botones sobresalen ~0,5 mm del marco y son una píldora de ~1/3 del grosor;
            # el Control de Cámara (16 y 17) queda casi al ras
            control = lado == "der" and largo == 13
            alto_z = min(self.D * 0.34, 2.9)
            sale = 0.12 if control else 0.5
            o = prisma("boton", alto_z, largo, 1.0, alto_z / 2, borde=0.28 if not control else 0.12, segs_borde=4)
            o.rotation_euler = (0, math.pi / 2, 0)
            un_mat(o, self.M["Lente" if control else "Marco"] if control else self.M["Marco"]); suave(o, 40)
            mover(o, x + (sale - 0.5 if lado == "der" else -(sale - 0.5)), yy, s.get("botones_z", 0))
        # bandas de antena del marco
        for y in s.get("antenas", [14.0, self.H - 14.0]):
            for lado in (1, -1):
                o = prisma("antena", 0.06, 1.0, self.D * 0.62, 0.0)
                un_mat(o, self.M["Antena"]); mover(o, lado * (self.W / 2 + 0.005), self.H / 2 - y, 0)
            for extremo in (1, -1):
                if y < 20 or y > self.H - 20:
                    pass
        for extremo, xs in ((-1, [self.W / 2 - 14.0]), (1, [-(self.W / 2 - 14.0)])):
            for x0 in xs:
                o = prisma("antena", 1.0, 0.06, self.D * 0.62, 0.0)
                un_mat(o, self.M["Antena"]); mover(o, x0, extremo * (self.H / 2 + 0.005), 0)
        # rejillas de parlante y micrófono a los lados del puerto
        n = s.get("agujeros", 6)
        for lado in (1, -1) if s.get("rejilla_doble", True) else (1,):
            for i in range(n):
                o = cilindro("rejilla", 0.45, 2.0, 16)
                o.rotation_euler = (math.pi / 2, 0, 0); un_mat(o, self.M["Rejilla"])
                mover(o, lado * (8.5 + i * 1.6), -self.H / 2 + 0.5, 0)
        # puerto USB-C abajo
        o = prisma("puerto", 8.6, self.D * 0.36, 2.0, self.D * 0.18)
        o.rotation_euler = (math.pi / 2, 0, 0); un_mat(o, self.M["Puerto"]); mover(o, 0, -self.H / 2 + 0.6, 0)
        lengua = prisma("puerto_contactos", 6.6, 0.7, 0.4, 0.3)
        lengua.rotation_euler = (math.pi / 2, 0, 0); un_mat(lengua, self.M["Contacto"]); mover(lengua, 0, -self.H / 2 - 0.42, 0)
        aro = aro_plano("puerto_aro", 8.9, self.D * 0.36 + 0.3, self.D * 0.18 + 0.15, 0.15)
        aro.rotation_euler = (math.pi / 2, 0, 0); un_mat(aro, self.M["Marco"]); mover(aro, 0, -self.H / 2 - 0.41, 0)
        if s.get("slug", "").startswith("galaxy"):  # bandeja SIM arriba, con su orificio
            b = aro_plano("bandeja_sim", 14.0, self.D * 0.42, self.D * 0.21, 0.12)
            b.rotation_euler = (-math.pi / 2, 0, 0); un_mat(b, self.M["Junta"]); mover(b, -self.W / 2 + 22.0, self.H / 2 + 0.006, 0)
            h = cilindro("bandeja_orificio", 0.45, 1.2, 16); h.rotation_euler = (math.pi / 2, 0, 0); un_mat(h, self.M["Rejilla"])
            mover(h, -self.W / 2 + 13.0, self.H / 2, 0)

    def panel(self):
        """panel de vidrio esmerilado en la parte baja del dorso (iPhone 17/18 Pro)"""
        p = self.s.get("panel")
        if not p:
            return
        x0, y0, w, h = p
        cx, cy = self.xy(x0 + w / 2, y0 + h / 2)
        o = prisma("panel_vidrio", w, h, 0.04, 9.0); un_mat(o, self.M["Vidrio"]); mover(o, cx, cy, self.zb - 0.01)

    def bisagra(self):
        if not self.s.get("bisagra"):
            return
        o = cilindro("bisagra", self.D / 2 * 0.98, self.H - 2 * self.s["radio"] * 0.3, 48, borde=0.6)
        o.rotation_euler = (math.pi / 2, 0, 0); un_mat(o, self.M["Marco"]); suave(o, 40)
        mover(o, -self.W / 2 + self.D / 2 * 0.2, 0, 0)

    def construir(self, ao=2048):
        self.cuerpo()
        self.panel()
        a = self.isla()
        self.camaras(a)
        self.botones()
        self.bisagra()
        if ao:
            hornear_ao(ao)
        # todo junto bajo un vacío, en metros
        raiz = bpy.data.objects.new(self.s["slug"], None)
        bpy.context.collection.objects.link(raiz)
        for ob in list(bpy.context.collection.objects):
            if ob is not raiz:
                ob.parent = raiz
        raiz.scale = (MM, MM, MM)
        # glTF es Y arriba: Blender Z arriba → el exportador convierte; dejamos el teléfono parado sobre Y de Blender
        raiz.rotation_euler = (math.pi / 2, 0, 0)
        return raiz


def salida_gltf(m):
    """nodo de grupo que el exportador glTF reconoce para la oclusión"""
    g = bpy.data.node_groups.get("glTF Material Output")
    if not g:
        g = bpy.data.node_groups.new("glTF Material Output", "ShaderNodeTree")
        g.interface.new_socket("Occlusion", in_out="INPUT", socket_type="NodeSocketFloat")
    n = m.node_tree.nodes.new("ShaderNodeGroup"); n.node_tree = g
    return n


def hornear_ao(res):
    """une las piezas, despliega UV y hornea la oclusión ambiental (sombras de contacto) a una textura"""
    obs = [o for o in bpy.context.collection.objects if o.type == "MESH"]
    bpy.ops.object.select_all(action="DESELECT")
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    ob.name = "telefono"
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.004, scale_to_bounds=False)
    bpy.ops.object.mode_set(mode="OBJECT")
    img = bpy.data.images.new("oclusion", res, res, alpha=False)
    for m in ob.data.materials:
        nt = m.node_tree
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = img
        nt.nodes.active = t
    esc = bpy.context.scene
    if not esc.world:
        esc.world = bpy.data.worlds.new("mundo")
    esc.world.light_settings.distance = 4.0
    esc.render.engine = "CYCLES"
    esc.cycles.device = "CPU"
    esc.cycles.samples = 24
    esc.render.bake.margin = 6
    bpy.ops.object.bake(type="AO")
    img.pack()
    for m in ob.data.materials:
        nt = m.node_tree
        t = nt.nodes.active
        sep = nt.nodes.new("ShaderNodeSeparateColor")
        nt.links.new(t.outputs["Color"], sep.inputs["Color"])
        g = salida_gltf(m)
        nt.links.new(sep.outputs["Red"], g.inputs["Occlusion"])
    return ob


def exportar(slug, destino):
    s = MODELOS[slug]
    limpiar()
    Telefono(s).construir()
    bpy.ops.export_scene.gltf(filepath=os.path.join(destino, f"{slug}.glb"), export_format="GLB", export_apply=True,
                              export_yup=True, export_extras=False, export_cameras=False, export_lights=False,
                              export_copyright="© 2026 Andrés Sabillón · Sabillón 3D · CC BY 4.0", export_image_format="JPEG", export_jpeg_quality=88)


if __name__ == "__main__":
    destino = sys.argv[1]
    os.makedirs(destino, exist_ok=True)
    slugs = sys.argv[2:] or list(MODELOS)
    for sl in slugs:
        exportar(sl, destino)
        print("ok", sl)
