"""Render 3D de verdad (Blender Cycles) de una escena3d: suelo con rejilla, vectores con brillo,
planos translúcidos, etiquetas, objeto cotidiano modelado, luz de estudio y cámara que orbita.

Se ejecuta con el Python que tiene `bpy` (pip install bpy, Python 3.11):
    /tmp/bpyenv/bin/python tools/b3d_render.py job.json [--budget 540]
El job lo escribe `make_video.py --solo-3d`. Guarda PNG numerados en job["out"]; si ya existen, se saltan,
así que se puede cortar y reanudar (útil con límites de tiempo).
"""
from __future__ import annotations

import json
import math
import os
import sys
import time

import bpy
from mathutils import Vector

FONT = os.path.join(os.path.dirname(__file__), "..", "assets", "fonts", "Inter-Black.otf")


def srgb(c):
    """(r,g,b) 0-255 sRGB -> lineal."""
    def f(x):
        x /= 255
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    return (f(c[0]), f(c[1]), f(c[2]), 1.0)


def ease_out(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def ease_out_back(x):
    x = min(1.0, max(0.0, x))
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


# ---------------------------------------------------------------- materiales
_MATS = {}


def mat(name, color, rough=0.35, metal=0.0, emit=0.0, alpha=1.0, coat=0.0, trans=0.0):
    key = (name, tuple(color), rough, metal, emit, alpha, coat, trans)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    col = srgb(color)
    b.inputs["Base Color"].default_value = col
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = col
        b.inputs["Emission Strength"].default_value = emit
    if coat:
        b.inputs["Coat Weight"].default_value = coat
    if trans:
        b.inputs["Transmission Weight"].default_value = trans
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        m.blend_method = "BLEND" if hasattr(m, "blend_method") else None
    _MATS[key] = m
    return m


def assign(obj, m):
    obj.data.materials.clear()
    obj.data.materials.append(m)
    return obj


def smooth(obj, bevel=0.0, segs=3):
    if bevel:
        md = obj.modifiers.new("bev", "BEVEL")
        md.width, md.segments = bevel, segs
        md.limit_method = "ANGLE"
    for p in obj.data.polygons:
        p.use_smooth = True
    return obj


def cube(loc, size, m, bevel=0.0, parent=None, name="c"):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = (size[0], size[1], size[2])
    bpy.ops.object.transform_apply(scale=True)
    smooth(o, bevel)
    assign(o, m)
    if parent:
        o.parent = parent
    return o


def cyl(loc, r, depth, m, rot=(0, 0, 0), parent=None, verts=48, name="cy"):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = name
    smooth(o)
    assign(o, m)
    if parent:
        o.parent = parent
    return o


def sphere(loc, r, m, parent=None, name="sp"):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=r, location=loc)
    o = bpy.context.object
    o.name = name
    smooth(o)
    assign(o, m)
    if parent:
        o.parent = parent
    return o


def empty(name, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(o)
    o.location = loc
    return o


# ---------------------------------------------------------------- objetos cotidianos
def build_dron():
    root = empty("dron")
    white = mat("dron_body", (236, 238, 245), rough=0.25, coat=0.6)
    dark = mat("dron_dark", (35, 37, 48), rough=0.4)
    orange = mat("dron_prop", (255, 140, 20), rough=0.3)
    disc = mat("dron_blur", (255, 170, 60), rough=0.5, alpha=0.25)
    led = mat("dron_led", (0, 230, 255), emit=8)
    cube((0, 0, 0), (0.2, 0.13, 0.05), white, bevel=0.04, parent=root, name="body")
    cube((0, 0, 0.045), (0.12, 0.08, 0.02), white, bevel=0.02, parent=root, name="top")
    sphere((0.2, 0, -0.03), 0.045, dark, parent=root, name="cam")
    sphere((0.235, 0, -0.03), 0.02, mat("lens", (20, 60, 120), rough=0.05, metal=0.5), parent=root, name="lens")
    cube((0.205, 0, 0.02), (0.01, 0.05, 0.008), led, parent=root, name="led")
    props = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            ang = math.atan2(sy, sx)
            L = 0.3
            cyl((sx * 0.15, sy * 0.15, 0.0), 0.018, L, dark, rot=(0, math.pi / 2, ang), parent=root, name="arm")
            mx, my = sx * 0.27, sy * 0.27
            cyl((mx, my, 0.02), 0.035, 0.06, dark, parent=root, name="motor")
            hub = empty("hub")
            hub.parent = root
            hub.location = (mx, my, 0.06)
            cyl((0, 0, 0), 0.13, 0.004, disc, parent=hub, name="blur")
            for k in range(2):
                b = cube((0, 0, 0.004), (0.12, 0.014, 0.004), orange, bevel=0.004, parent=hub, name="blade")
                b.rotation_euler = (0, 0, k * math.pi / 2)
            props.append(hub)
    for sx in (-1, 1):  # patas
        cyl((0, sx * 0.09, -0.07), 0.01, 0.28, dark, rot=(0, math.pi / 2, 0), parent=root, name="skid")
    root["props"] = [p.name for p in props]
    return root, props, 0.32


def build_coche():
    root = empty("coche")
    red = mat("car_paint", (225, 30, 45), rough=0.2, metal=0.4, coat=1.0)
    glass = mat("car_glass", (30, 50, 70), rough=0.05, metal=0.2)
    tire = mat("tire", (22, 22, 26), rough=0.8)
    rim = mat("rim", (200, 205, 215), rough=0.2, metal=1.0)
    light = mat("headlight", (255, 245, 200), emit=6)
    tail = mat("taillight", (255, 20, 30), emit=4)
    cube((0, 0, 0.13), (0.36, 0.17, 0.07), red, bevel=0.05, parent=root, name="body")
    cube((-0.04, 0, 0.24), (0.2, 0.15, 0.06), glass, bevel=0.05, parent=root, name="cabin")
    cube((-0.04, 0, 0.30), (0.17, 0.14, 0.012), red, bevel=0.01, parent=root, name="roof")
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl((sx * 0.22, sy * 0.165, 0.07), 0.07, 0.05, tire, rot=(math.pi / 2, 0, 0), parent=root, name="tire")
            cyl((sx * 0.22, sy * 0.19, 0.07), 0.04, 0.012, rim, rot=(math.pi / 2, 0, 0), parent=root, name="rim")
    for sy in (-1, 1):
        cube((0.36, sy * 0.11, 0.15), (0.008, 0.035, 0.018), light, parent=root, name="hl")
        cube((-0.36, sy * 0.12, 0.16), (0.008, 0.03, 0.014), tail, parent=root, name="tl")
    return root, [], 0.4


def build_taza():
    root = empty("taza")
    cer = mat("ceramic", (248, 248, 250), rough=0.15, coat=0.8)
    coffee = mat("coffee", (70, 38, 18), rough=0.1)
    crema = mat("crema", (196, 140, 90), rough=0.3)
    plate = mat("plate", (240, 240, 245), rough=0.2, coat=0.5)
    # cuerpo hueco: cilindro + solidify
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.14, depth=0.24, location=(0, 0, 0.14), end_fill_type="NOTHING")
    body = bpy.context.object
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="DESELECT")
    bpy.ops.object.mode_set(mode="OBJECT")
    md = body.modifiers.new("sol", "SOLIDIFY")
    md.thickness = 0.015
    smooth(body)
    assign(body, cer)
    body.parent = root
    cyl((0, 0, 0.03), 0.14, 0.02, cer, parent=root, name="bottom")
    cyl((0, 0, 0.22), 0.13, 0.01, coffee, parent=root, name="coffee")
    cyl((0, 0, 0.226), 0.07, 0.004, crema, parent=root, name="crema")
    bpy.ops.mesh.primitive_torus_add(major_radius=0.065, minor_radius=0.016, location=(0.165, 0, 0.15), rotation=(math.pi / 2, 0, 0))
    h = bpy.context.object
    smooth(h)
    assign(h, cer)
    h.parent = root
    cyl((0, 0, 0.012), 0.24, 0.016, plate, parent=root, name="plate")
    return root, [], 0.28


def build_pelota():
    root = empty("pelota")
    orange = mat("ball", (255, 120, 20), rough=0.45, coat=0.3)
    line = mat("ballline", (30, 20, 15), rough=0.5)
    sphere((0, 0, 0.16), 0.16, orange, parent=root, name="ball")
    for rot in ((0, 0, 0), (math.pi / 2, 0, 0), (0, math.pi / 2, 0)):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.161, minor_radius=0.005, location=(0, 0, 0.16), rotation=rot)
        t = bpy.context.object
        smooth(t)
        assign(t, line)
        t.parent = root
    return root, [], 0.18


OBJECTS = {"dron": build_dron, "coche": build_coche, "taza": build_taza, "pelota": build_pelota}


# ---------------------------------------------------------------- escena
def setup_world(job):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = job.get("samples", 12)
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.03
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 6
    sc.cycles.transparent_max_bounces = 8
    sc.render.use_persistent_data = True
    sc.render.resolution_x, sc.render.resolution_y = job["w"], job["h"]
    sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Medium High Contrast"
    sc.render.threads_mode = "FIXED"
    sc.render.threads = job.get("threads", os.cpu_count() or 4)
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes["Background"]
    # degradado: azul noche arriba, morado abajo
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.35
    ramp.color_ramp.elements[0].color = srgb((40, 14, 70))
    ramp.color_ramp.elements[1].position = 0.75
    ramp.color_ramp.elements[1].color = srgb((10, 14, 40))
    mapr = nt.nodes.new("ShaderNodeMapRange")
    mapr.inputs["From Min"].default_value = -1
    nt.links.new(tc.outputs["Window"], sep.inputs[0])
    nt.links.new(sep.outputs["Y"], ramp.inputs[0])
    lp = nt.nodes.new("ShaderNodeLightPath")
    mix = nt.nodes.new("ShaderNodeMixRGB")
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    mix.inputs[1].default_value = srgb((60, 60, 90))  # luz ambiente suave en reflejos
    nt.links.new(ramp.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 1.0


def floor(center, R):
    """Suelo oscuro brillante con rejilla luminosa de paso 1 que se desvanece con la distancia."""
    size = max(14, R * 8)
    bpy.ops.mesh.primitive_plane_add(size=size, location=(center[0], center[1], 0))
    p = bpy.context.object
    m = bpy.data.materials.new("floor")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = srgb((14, 14, 30))
    b.inputs["Roughness"].default_value = 0.5
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])

    def line(axis):
        # distancia a la línea entera más cercana
        add = nt.nodes.new("ShaderNodeMath"); add.operation = "ADD"; add.inputs[1].default_value = center[0 if axis == "X" else 1] + 0.5
        nt.links.new(sep.outputs[axis], add.inputs[0])
        fr = nt.nodes.new("ShaderNodeMath"); fr.operation = "FRACT"
        nt.links.new(add.outputs[0], fr.inputs[0])
        sub = nt.nodes.new("ShaderNodeMath"); sub.operation = "SUBTRACT"; sub.inputs[1].default_value = 0.5
        nt.links.new(fr.outputs[0], sub.inputs[0])
        ab = nt.nodes.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"
        nt.links.new(sub.outputs[0], ab.inputs[0])
        gt = nt.nodes.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.488
        nt.links.new(ab.outputs[0], gt.inputs[0])
        return gt
    mx = nt.nodes.new("ShaderNodeMath"); mx.operation = "MAXIMUM"
    nt.links.new(line("X").outputs[0], mx.inputs[0])
    nt.links.new(line("Y").outputs[0], mx.inputs[1])
    # desvanecer con la distancia al centro
    ln = nt.nodes.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"
    nt.links.new(tc.outputs["Object"], ln.inputs[0])
    fade = nt.nodes.new("ShaderNodeMapRange")
    fade.inputs["From Min"].default_value = R * 0.6
    fade.inputs["From Max"].default_value = R * 2.6
    fade.inputs["To Min"].default_value = 1.0
    fade.inputs["To Max"].default_value = 0.0
    nt.links.new(ln.outputs["Value"], fade.inputs["Value"])
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
    nt.links.new(mx.outputs[0], mul.inputs[0])
    nt.links.new(fade.outputs[0], mul.inputs[1])
    mul2 = nt.nodes.new("ShaderNodeMath"); mul2.operation = "MULTIPLY"; mul2.inputs[1].default_value = 1.6
    nt.links.new(mul.outputs[0], mul2.inputs[0])
    b.inputs["Emission Color"].default_value = srgb((120, 110, 255))
    nt.links.new(mul2.outputs[0], b.inputs["Emission Strength"])
    p.data.materials.append(m)
    return p


def lights(center, R):
    def area(loc, energy, size, color):
        bpy.ops.object.light_add(type="AREA", location=loc)
        L = bpy.context.object
        L.data.energy = energy
        L.data.size = size
        L.data.color = color
        d = Vector(center) - L.location
        L.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        return L
    k = R * R
    c = Vector(center)
    area(c + Vector((R * 1.8, -R * 2.2, R * 3.4)), 800 * k, R * 3.0, (1.0, 0.97, 0.92))   # principal
    area(c + Vector((-R * 2.5, -R * 0.5, R * 2.5)), 160 * k, R * 2.0, (0.75, 0.85, 1.0))  # relleno frío
    area(c + Vector((-R * 0.8, R * 2.8, R * 1.6)), 700 * k, R * 1.2, (0.85, 0.45, 1.0))   # contraluz morado


def arrow(name, color, dashed):
    """Flecha de radio 1 a lo largo de +Z con longitud 1 (se escala por fotograma). Devuelve (raíz, tallo, punta)."""
    root = empty(name)
    m = mat("vec_" + name, color, rough=0.25, emit=1.6, coat=0.6)
    if dashed:
        shaft = empty(name + "_dash")
        shaft.parent = root
        n = 9
        for k in range(n):
            o = cyl((0, 0, (k + 0.5) / n), 1.0, 0.55 / n, m, parent=shaft, verts=24, name=name + "_d")
            o["dash"] = 1
    else:
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=1.0, depth=1.0, location=(0, 0, 0.5))
        shaft = bpy.context.object
        bpy.ops.object.transform_apply(location=True)
        smooth(shaft)
        assign(shaft, m)
        shaft.parent = root
    bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=1.0, radius2=0.0, depth=1.0, location=(0, 0, 0.5))
    tip = bpy.context.object
    bpy.ops.object.transform_apply(location=True)
    smooth(tip)
    assign(tip, m)
    tip.parent = root
    return root, shaft, tip, m


def label(text, color, size):
    bpy.ops.object.text_add()
    t = bpy.context.object
    t.data.body = text
    try:
        t.data.font = bpy.data.fonts.load(os.path.abspath(FONT), check_existing=True)
    except Exception:
        pass
    t.data.align_x, t.data.align_y = "CENTER", "CENTER"
    t.data.size = size
    t.data.extrude = size * 0.06
    t.data.bevel_depth = size * 0.02
    m = mat("lab_" + text, color, rough=0.3, emit=2.2)
    t.data.materials.append(m)
    # contorno oscuro detrás (copia más gruesa)
    bpy.ops.object.text_add()
    o = bpy.context.object
    o.data.body = text
    o.data.font = t.data.font
    o.data.align_x, o.data.align_y = "CENTER", "CENTER"
    o.data.size = size
    o.data.offset = size * 0.07
    o.data.extrude = size * 0.03
    o.data.materials.append(mat("lab_shadow", (5, 5, 12), rough=0.9))
    o.parent = t
    o.location = (0, 0, -size * 0.08)
    return t


def hide(o, h):
    o.hide_render = h
    for ch in o.children_recursive:
        if not ch.get("dash"):
            ch.hide_render = h


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def main():
    job = json.load(open(sys.argv[1]))
    budget = float(sys.argv[sys.argv.index("--budget") + 1]) if "--budget" in sys.argv else 1e9
    out = job["out"]
    os.makedirs(out, exist_ok=True)
    frames = job["frames"]  # lista de tiempos locales lt
    todo = [(k, lt) for k, lt in enumerate(frames) if not os.path.exists(os.path.join(out, f"{k:04d}.png"))]
    if not todo:
        print("[b3d] nada que hacer", out)
        return
    t_start = time.time()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    setup_world(job)

    segs = job["segs"]
    pts = [Vector((0, 0, 0))] + [Vector(s["o"]) for s in segs] + [Vector(s["e"]) for s in segs]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    center = (lo + hi) / 2
    R = max(1.4, (hi - lo).length / 2 + 0.5)
    floor(center, R)
    lights(center, R)

    # ejes discretos
    ax_m = [mat("ax0", (255, 110, 110), emit=1.2, rough=0.5), mat("ax1", (120, 255, 140), emit=1.2, rough=0.5),
            mat("ax2", (120, 190, 255), emit=1.2, rough=0.5)]
    ejes = (list(job.get("ejes") or []) + ["x", "y", "z"])[:3]
    a1 = max(hi.x, hi.y) + 1.2
    rad = R * 0.006
    for i, lab in enumerate(ejes):
        if not lab:
            continue
        end = [0, 0, 0]
        end[i] = a1 if i < 2 else max(1.6, hi.z + 0.6)
        mid = [e / 2 for e in end]
        rot = ((0, math.pi / 2, 0), (-math.pi / 2, 0, 0), (0, 0, 0))[i]
        cyl(mid, rad, max(end), ax_m[i], rot=rot, verts=16, name="axis")
        if lab not in ("x", "y", "z"):
            t = label(lab, ((255, 140, 140), (140, 255, 160), (140, 200, 255))[i], R * 0.11)
            t.location = Vector(end) + Vector((0, 0, R * 0.08))
            t["bill"] = 1

    # vectores
    vec_objs = []
    for s in segs:
        root, shaft, tip, m = arrow("v" + str(len(vec_objs)), s["color"], s["dashed"])
        lab = None
        if s["name"] and not s["name"].startswith("_"):
            lab = label(s["name"].strip(), s["color"], R * 0.14)
            lab["bill"] = 1
        vec_objs.append((root, shaft, tip, m, lab))

    # planos
    plane_objs = []
    for pl in job["planes"]:
        a, b = Vector(pl["a"]), Vector(pl["b"])
        me = bpy.data.meshes.new("pl")
        me.from_pydata([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)], [], [(0, 1, 2, 3)])
        o = bpy.data.objects.new("plane", me)
        bpy.context.collection.objects.link(o)
        m = mat("plane_" + str(len(plane_objs)), pl["color"], rough=0.15, alpha=0.32, emit=0.5)
        o.data.materials.append(m)
        lab = None
        if pl.get("label"):
            lab = label(pl["label"], pl["color"], R * 0.1)
            lab["bill"] = 1
        plane_objs.append((o, a, b, lab))

    # objeto cotidiano
    obj = props = None
    osize = 0.3
    if job.get("objeto") in OBJECTS:
        obj, props, osize = OBJECTS[job["objeto"]]()
        obj.scale = (R / 1.35,) * 3

    # cámara
    bpy.ops.object.camera_add()
    cam = bpy.context.object
    bpy.context.scene.camera = cam
    cam.data.lens = 32
    cam.data.dof.use_dof = True
    cam.data.dof.aperture_fstop = 4.0
    cam.data.dof.focus_distance = R * 3.4
    look_target = center + Vector((0, 0, R * 0.05))

    bills = [o for o in bpy.data.objects if o.get("bill")]
    sc = bpy.context.scene
    fps = job["fps"]
    t0 = frames[0]
    dur = max(0.5, frames[-1] - t0)

    def place(lt):
        u = (lt - t0) / dur
        az = math.radians(job["azimut"] + job["orbita"] * lt)
        el = math.radians(job["elevacion"])
        dist = R * (2.45 - 0.2 * ease_out(u))  # se acerca un poco durante la escena
        # mismo sentido que la vista 2D: azimut gira el contenido; la cámara mira desde -y girada
        phi = -math.pi / 2 - az
        cam.location = look_target + Vector((dist * math.cos(el) * math.cos(phi), dist * math.cos(el) * math.sin(phi), dist * math.sin(el)))
        look_at(cam, look_target)
        cam.data.dof.focus_distance = (cam.location - look_target).length

        # vectores
        for (root, shaft, tip, m, lab), s in zip(vec_objs, segs):
            t_ap = s["appear"]
            p = ease_out((lt - t_ap) / 0.5) if t_ap is not None else 1.0
            o, e = Vector(s["o"]), Vector(s["e"])
            d = e - o
            L = d.length * p
            if L < 1e-3:
                hide(root, True)
                if lab:
                    hide(lab, True)
                continue
            hide(root, False)
            pulse = 1.0 + 0.35 * max(0.0, 1 - (lt - t_ap) / 0.6) if t_ap is not None else 1.0
            r = R * 0.022 * pulse
            head = min(L * 0.45, R * 0.16 * pulse)
            root.location = o
            root.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
            shaft.scale = (r, r, max(1e-3, L - head))
            tip.scale = (r * 2.8, r * 2.8, head)
            tip.location = (0, 0, L - head)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.6 + 5 * max(0.0, 1 - (lt - (t_ap or -9)) / 0.5)
            for ch in shaft.children:  # tramos discontinuos
                ch.hide_render = ch.location.z > (L - head)
            if lab:
                q = ease_out_back((lt - (t_ap or -9) - 0.35) / 0.4)
                hide(lab, q <= 0.01)
                # junto a la punta, empujada hacia fuera del centro del dibujo
                tipp = o + d * p
                out_dir = tipp - center
                out_dir.z = 0
                if out_dir.length < 1e-3:
                    out_dir = d.normalized()
                out_dir.normalize()
                lab.location = o + d * p * 0.8 + out_dir * R * 0.2 + Vector((0, 0, R * 0.1))
                lab.scale = (max(0.01, q),) * 3

        # planos
        for (o, a, b, lab), pl in zip(plane_objs, job["planes"]):
            t_ap = pl["appear"]
            p = ease_out((lt - t_ap) / 0.6) if t_ap is not None else 1.0
            hide(o, p <= 0)
            lo_, hi_ = -0.35 * p, 0.35 + 0.9 * p
            corners = [lo_ * a + lo_ * b, hi_ * a + lo_ * b, hi_ * a + hi_ * b, lo_ * a + hi_ * b]
            for v, c in zip(o.data.vertices, corners):
                v.co = c
            o.data.update()
            if lab:
                hide(lab, p < 0.9)
                lab.location = sum(corners, Vector()) / 4 + Vector((0, 0, R * 0.05))

        # objeto: viaja a la punta del último vector visible (como en la vista 2D)
        if obj:
            pos, prev = Vector((0, 0, 0)), Vector((0, 0, 0))
            for s in segs:
                t_ap = s["appear"]
                if t_ap is None or lt >= t_ap:
                    p = ease_out((lt - t_ap) / 0.9) if t_ap is not None else 1.0
                    if not s["dashed"]:
                        prev = pos
                        pos = Vector(s["o"]) + (Vector(s["e"]) - Vector(s["o"])) * p
            if job["objeto"] == "dron":
                pos = pos + Vector((0, 0, R * 0.08 + 0.05 * math.sin(lt * 4)))
                vel = pos - prev
                obj.rotation_euler = (0.08 * math.sin(lt * 3), 0.1 * math.cos(lt * 2.3), math.atan2(vel.y, vel.x) if vel.length > 0.05 else 0)
                for k, h in enumerate(props):
                    h.rotation_euler = (0, 0, lt * 37 * (1 if k % 3 == 0 else -1))
            elif job["objeto"] == "coche":
                vel = pos - prev
                obj.rotation_euler = (0, 0, math.atan2(vel.y, vel.x) if vel.length > 0.05 else 0)
            obj.location = pos

        for bo in bills:
            look = cam.location - bo.location
            bo.rotation_euler = look.to_track_quat("Z", "Y").to_euler()

    done = 0
    for k, lt in todo:
        if time.time() - t_start > budget:
            break
        place(lt)
        sc.render.filepath = os.path.join(out, f"{k:04d}.png")
        bpy.ops.render.render(write_still=True)
        done += 1
    left = len(todo) - done
    print(f"[b3d] {out}: {done} fotogramas en {time.time() - t_start:.0f}s, quedan {left}")


if __name__ == "__main__":
    main()
