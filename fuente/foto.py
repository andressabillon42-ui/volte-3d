"""Sabillón 3D · © 2026 Andrés Sabillón · CC BY 4.0

Render fotográfico (Cycles, trazado de rayos) de cada diseño: dorso y frente con luz de estudio.
Uso: python3 foto.py <salida_dir> <hdri.hdr> [slug ...]"""
import sys, os, math
import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modelos import MODELOS
import fabrica


def escena_foto(hdri, ancho=1000, alto=1250, muestras=56):
    esc = bpy.context.scene
    esc.render.engine = "CYCLES"
    esc.cycles.device = "CPU"
    esc.cycles.samples = muestras
    esc.cycles.use_denoising = True
    try:
        esc.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    esc.render.resolution_x, esc.render.resolution_y = ancho, alto
    esc.render.film_transparent = True
    esc.render.image_settings.file_format = "PNG"
    esc.render.image_settings.color_mode = "RGBA"
    try:
        esc.view_settings.view_transform = "Khronos PBR Neutral"
    except Exception:
        esc.view_settings.view_transform = "Standard"
    esc.view_settings.exposure = -0.35
    w = bpy.data.worlds.new("estudio") if not esc.world else esc.world
    esc.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(hdri)
    mapa = nt.nodes.new("ShaderNodeMapping"); coord = nt.nodes.new("ShaderNodeTexCoord")
    mapa.inputs["Rotation"].default_value = (0, 0, 3.2)
    fondo = nt.nodes.new("ShaderNodeBackground"); fondo.inputs["Strength"].default_value = 1.0
    sal = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(coord.outputs["Generated"], mapa.inputs["Vector"]); nt.links.new(mapa.outputs["Vector"], env.inputs["Vector"])
    nt.links.new(env.outputs["Color"], fondo.inputs["Color"]); nt.links.new(fondo.outputs["Background"], sal.inputs["Surface"])
    # luz de recorte suave arriba a la izquierda y un rebote desde abajo, como en una foto de producto
    for nombre, pos, energia, tam in (("clave", (-0.25, -0.35, 0.35), 18.0, 0.35), ("contra", (0.3, 0.3, 0.25), 10.0, 0.25), ("rebote", (0.0, -0.3, -0.25), 4.0, 0.4)):
        l = bpy.data.lights.new(nombre, "AREA"); l.energy = energia; l.size = tam
        o = bpy.data.objects.new(nombre, l); esc.collection.objects.link(o); o.location = pos
        o.rotation_euler = (Vector((0, 0, 0)) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()


def camara(raiz, giro, inclinacion=-0.26):
    raiz.rotation_mode = "XZY"
    raiz.rotation_euler = (math.pi / 2, inclinacion, giro)
    bpy.context.view_layer.update()
    cam = bpy.data.cameras.new("cam"); cam.lens = 85
    o = bpy.data.objects.new("cam", cam); bpy.context.scene.collection.objects.link(o)
    bpy.context.scene.camera = o
    # encuadre: la cámara mira al centro desde -Y, a la distancia que entra el teléfono con margen
    pts = [raiz.matrix_world @ Vector(c) for ob in raiz.children_recursive if ob.type == "MESH" for c in ob.bound_box]
    pts = [ob.matrix_world @ Vector(c) for ob in bpy.context.scene.objects if ob.type == "MESH" for c in ob.bound_box]
    cen = sum(pts, Vector()) / len(pts)
    alto = max(p.z for p in pts) - min(p.z for p in pts)
    dist = alto * 0.86 / (2 * math.tan(cam.angle_y / 2)) if hasattr(cam, "angle_y") else alto * 4
    o.location = (cen.x, cen.y - dist, cen.z + dist * 0.06)
    o.rotation_euler = (Vector(cen) - o.location).to_track_quat("-Z", "Y").to_euler()


def fotografiar(slug, destino, hdri):
    fabrica.limpiar()
    raiz = fabrica.Telefono(MODELOS[slug]).construir(ao=0)
    escena_foto(hdri)
    bpy.context.scene.render.resolution_x, bpy.context.scene.render.resolution_y = 1000, 1250
    for vista, giro in (("dorso", math.pi + 0.42), ("frente", 0.42)):
        for o in [o for o in bpy.context.scene.objects if o.type == "CAMERA"]:
            bpy.data.objects.remove(o)
        camara(raiz, giro)
        bpy.context.scene.render.filepath = os.path.join(destino, f"{slug}-{vista}.png")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    destino, hdri = sys.argv[1], sys.argv[2]
    os.makedirs(destino, exist_ok=True)
    for sl in sys.argv[3:] or list(MODELOS):
        fotografiar(sl, destino, hdri)
        print("foto", sl, flush=True)
