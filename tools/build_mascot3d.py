"""Modela en Blender un castor 3D sencillo (estilo de "Armado de Ingenio") y renderiza
un atlas de sprites con transparencia: posiciones de boca x ojos x expresiones.

Uso (necesita Blender como módulo: pip install bpy, o el Blender normal):
    python tools/build_mascot3d.py            # todas las sprites
    python tools/build_mascot3d.py --preview  # solo una hoja de muestra
    blender -b -P tools/build_mascot3d.py     # con Blender instalado

Salida: assets/mascot/rig3d/<expresion>_<ojos>_<boca>.png  (boca 0..4, ojos o/c)
Se renderiza UNA vez; el vídeo solo elige la sprite según la voz.
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "mascot" / "rig3d"

EXPRESSIONS = ["neutral", "feliz", "serio", "sorpresa"]
MOUTHS = 5  # 0 = cerrada ... 4 = muy abierta
RES = (720, 900)


# ---------- utilidades ----------
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(name, rgb, rough=0.55, sss=0.0, spec=0.3, emit=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in b.inputs:
        b.inputs["Specular IOR Level"].default_value = spec
    if sss and "Subsurface Weight" in b.inputs:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (0.3, 0.15, 0.1)
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = 1.0
    return m


def srgb(h):
    """Color hex sRGB -> lineal."""
    h = h.lstrip("#")
    c = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def ellipsoid(name, loc, scale, material, subdiv=3, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.shade_smooth()
    o.data.materials.append(material)
    if parent:
        o.parent = parent
    return o


def rounded_box(name, loc, dims, material, bevel=0.03, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0))
    o = bpy.context.object
    o.name = name
    o.scale = (dims[0] / 2, dims[1] / 2, dims[2] / 2)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = loc
    o.rotation_euler = rot
    m = o.modifiers.new("bevel", "BEVEL")
    m.width = bevel
    m.segments = 6
    bpy.ops.object.shade_smooth()
    o.data.materials.append(material)
    if parent:
        o.parent = parent
    return o


# ---------- modelo ----------
def build():
    clear()
    sc = bpy.context.scene
    fur = mat("fur", srgb("#8a5a36"), rough=0.8, sss=0.05)
    fur_dark = mat("fur_dark", srgb("#5e3a22"), rough=0.85)
    muzzle = mat("muzzle", srgb("#d9b48c"), rough=0.75, sss=0.08)
    nose_m = mat("nose", srgb("#2a1a14"), rough=0.25, spec=0.6)
    white = mat("white", srgb("#f5f2ea"), rough=0.35)
    eye_w = mat("eye_white", srgb("#fbfbf8"), rough=0.2, spec=0.5)
    iris = mat("iris", srgb("#3b2416"), rough=0.15, spec=0.6)
    pupil = mat("pupil", srgb("#0b0706"), rough=0.1, spec=0.7)
    mouth_in = mat("mouth_in", srgb("#4a1414"), rough=0.6)
    tongue = mat("tongue", srgb("#d9636a"), rough=0.45, sss=0.1)
    teeth = mat("teeth", srgb("#fff8e6"), rough=0.25, spec=0.5)
    vest = mat("vest", srgb("#f07a22"), rough=0.6)
    vest_dark = mat("vest_dark", srgb("#2b2b2e"), rough=0.7)
    shirt = mat("shirt", srgb("#f2f2f2"), rough=0.7)

    rig = {}
    # cuerpo (busto): camiseta, armilla y cuello oscuro
    ellipsoid("torso", (0, 0, -1.6), (0.95, 0.68, 0.95), shirt)
    ellipsoid("vest_l", (-0.4, -0.05, -1.6), (0.6, 0.66, 0.96), vest, rot=(0, 0, math.radians(-8)))
    ellipsoid("vest_r", (0.4, -0.05, -1.6), (0.6, 0.66, 0.96), vest, rot=(0, 0, math.radians(8)))
    bpy.ops.mesh.primitive_torus_add(location=(0, 0, -0.78), major_radius=0.48, minor_radius=0.11)
    collar = bpy.context.object
    collar.scale = (1.0, 0.85, 1.0)
    bpy.ops.object.shade_smooth()
    collar.data.materials.append(vest_dark)
    rounded_box("zip", (0, -0.66, -1.5), (0.05, 0.04, 0.95), vest_dark, bevel=0.015)
    rounded_box("badge", (0.4, -0.66, -1.2), (0.34, 0.05, 0.13), vest_dark, bevel=0.02)
    # brazos con manga blanca
    for s_ in (-1, 1):
        ellipsoid(f"sleeve_{s_}", (0.88 * s_, 0.0, -1.12), (0.27, 0.27, 0.24), shirt)
        ellipsoid(f"arm_{s_}", (0.98 * s_, -0.05, -1.62), (0.2, 0.2, 0.5), fur, rot=(0, math.radians(-10 * s_), 0))
        ellipsoid(f"hand_{s_}", (1.05 * s_, -0.12, -2.1), (0.18, 0.16, 0.17), fur_dark)
    # cuello
    ellipsoid("neck", (0, 0, -0.62), (0.42, 0.38, 0.3), fur)

    # cabeza
    head = ellipsoid("head", (0, 0, 0.25), (1.0, 0.9, 0.92), fur)
    rig["head"] = head
    ellipsoid("cheek_l", (-0.48, -0.42, -0.02), (0.42, 0.36, 0.36), fur, parent=None)
    ellipsoid("cheek_r", (0.48, -0.42, -0.02), (0.42, 0.36, 0.36), fur)
    ellipsoid("muzzle", (0, -0.68, -0.08), (0.52, 0.34, 0.38), muzzle)
    # orejas
    for s in (-1, 1):
        ellipsoid(f"ear_{s}", (0.78 * s, 0.05, 0.95), (0.24, 0.13, 0.24), fur)
        ellipsoid(f"ear_in_{s}", (0.78 * s, -0.06, 0.95), (0.14, 0.05, 0.15), fur_dark)
    # mechón
    for i, (x, z, r) in enumerate([(-0.15, 1.12, 25), (0.05, 1.18, -5), (0.22, 1.12, -30)]):
        bpy.ops.mesh.primitive_cone_add(radius1=0.13, depth=0.42, location=(x, -0.05, z), rotation=(math.radians(-10), math.radians(r), 0))
        o = bpy.context.object
        bpy.ops.object.shade_smooth()
        o.data.materials.append(fur)
    # nariz
    ellipsoid("nose", (0, -0.98, 0.10), (0.2, 0.12, 0.13), nose_m)
    ellipsoid("nose_hi", (-0.05, -1.07, 0.16), (0.045, 0.02, 0.03), white)

    # ojos (grupo para parpadeo y tamaño)
    for s, side in ((-1, "l"), (1, "r")):
        eye = bpy.data.objects.new(f"eye_{side}", None)
        sc.collection.objects.link(eye)
        eye.location = (0.34 * s, -0.76, 0.44)
        ellipsoid(f"eyew_{side}", (0, 0, 0), (0.2, 0.13, 0.24), eye_w, parent=eye)
        ellipsoid(f"iris_{side}", (0.02 * -s, -0.1, -0.01), (0.13, 0.06, 0.15), iris, parent=eye)
        ellipsoid(f"pupil_{side}", (0.02 * -s, -0.14, -0.01), (0.075, 0.04, 0.09), pupil, parent=eye)
        ellipsoid(f"glint_{side}", (0.05 * -s + 0.03, -0.18, 0.07), (0.035, 0.015, 0.035), white, parent=eye)
        rig[f"eye_{side}"] = eye
        brow = rounded_box(f"brow_{side}", (0.34 * s, -0.8, 0.74), (0.3, 0.08, 0.08), fur_dark, bevel=0.035)
        rig[f"brow_{side}"] = brow

    # boca: cavidad + lengua + dientes. Pivote justo bajo la nariz.
    mouth = bpy.data.objects.new("mouth", None)
    sc.collection.objects.link(mouth)
    mouth.location = (0, -0.96, -0.2)
    cav = ellipsoid("cavity", (0, 0, -0.04), (0.26, 0.09, 0.1), mouth_in, parent=mouth)
    tng = ellipsoid("tongue", (0, -0.01, -0.12), (0.17, 0.07, 0.05), tongue, parent=mouth)
    t1 = rounded_box("tooth_l", (-0.058, -0.1, -0.06), (0.105, 0.05, 0.17), teeth, bevel=0.022, parent=mouth)
    t2 = rounded_box("tooth_r", (0.058, -0.1, -0.06), (0.105, 0.05, 0.17), teeth, bevel=0.022, parent=mouth)
    # labio superior (dos lóbulos del hocico) por encima de los dientes
    ellipsoid("lip_l", (-0.14, -1.0, -0.12), (0.18, 0.1, 0.1), muzzle)
    ellipsoid("lip_r", (0.14, -1.0, -0.12), (0.18, 0.1, 0.1), muzzle)
    # labio inferior / mandíbula que baja al hablar
    jaw = ellipsoid("jaw", (0, -0.9, -0.36), (0.24, 0.14, 0.09), muzzle)
    rig.update(mouth=mouth, cavity=cav, tongue=tng, teeth=(t1, t2), jaw=jaw)

    # cámara y luces
    bpy.ops.object.camera_add(location=(0.0, -9.5, 0.05), rotation=(math.radians(89), 0, 0))
    cam = bpy.context.object
    cam.data.lens = 70
    sc.camera = cam
    def area(name, loc, power, size, color=(1, 1, 1)):
        bpy.ops.object.light_add(type="AREA", location=loc)
        L = bpy.context.object
        L.name = name
        L.data.energy = power
        L.data.size = size
        L.data.color = color
        d = Vector((0, 0, 0)) - L.location
        L.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    area("key", (-3.5, -5, 4), 900, 4, (1.0, 0.96, 0.9))
    area("fill", (4.5, -4, 1), 300, 5, (0.85, 0.9, 1.0))
    area("rim", (0, 4, 4), 700, 3, (1.0, 0.9, 0.8))

    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 32
    sc.cycles.use_denoising = True
    sc.render.film_transparent = True
    sc.render.resolution_x, sc.render.resolution_y = RES
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = "Standard"
    sc.world = bpy.data.worlds.new("w")
    sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.35
    return rig


# ---------- poses ----------
def pose(rig, expr: str, eyes_open: bool, mouth: int):
    o = mouth / (MOUTHS - 1)  # 0..1
    # ojos
    eye_scale = {"sorpresa": 1.18, "serio": 0.92}.get(expr, 1.0)
    for side in ("l", "r"):
        e = rig[f"eye_{side}"]
        e.scale = (eye_scale, eye_scale, eye_scale * (1.0 if eyes_open else 0.08))
        if expr == "feliz" and eyes_open:
            e.scale.z *= 0.8  # ojos "sonrientes"
    # cejas: altura y ángulo (s=-1 izq, 1 der)
    lift, tilt = {"neutral": (0.0, 0), "feliz": (0.09, 0), "serio": (-0.08, 22), "sorpresa": (0.14, -4)}[expr]
    for s, side in ((-1, "l"), (1, "r")):
        b = rig[f"brow_{side}"]
        b.location.z = 0.74 + lift
        b.rotation_euler = (0, math.radians(tilt * -s), 0)
    # boca: la cavidad crece hacia abajo, la mandíbula baja, la lengua asoma
    smile = 1.15 if expr == "feliz" else 1.0
    rig["cavity"].scale = (0.22 * smile * (1 + 0.2 * o), 0.09, 0.03 + 0.2 * o)
    rig["cavity"].location.z = -0.06 - 0.12 * o
    rig["tongue"].location.z = -0.08 - 0.22 * o
    rig["tongue"].scale = (0.15, 0.07, 0.03 + 0.04 * o)
    rig["jaw"].location.z = -0.3 - 0.3 * o
    head = rig["head"]
    head.scale = (1.0, 0.9, 0.92 + 0.02 * o)


def render_all(rig, preview=False):
    OUT.mkdir(parents=True, exist_ok=True)
    sc = bpy.context.scene
    combos = [(e, eo, m) for e in EXPRESSIONS for eo in (True, False) for m in range(MOUTHS)]
    if preview:
        combos = [("neutral", True, 0), ("neutral", True, 4), ("feliz", True, 2), ("serio", True, 1), ("sorpresa", True, 3), ("neutral", False, 0)]
        sc.cycles.samples = 24
    for e, eo, m in combos:
        pose(rig, e, eo, m)
        if not eo and m not in (0, 2, 4):
            continue  # el parpadeo dura 3 fotogramas: basta con 3 bocas
        sc.render.filepath = str(OUT / f"{e}_{'o' if eo else 'c'}_{m}.png")
        if "--skip-existing" in sys.argv and Path(sc.render.filepath).exists():
            continue
        bpy.ops.render.render(write_still=True)
        print("ok", sc.render.filepath, flush=True)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    r = build()
    render_all(r, preview="--preview" in argv)
