# Nash work sample: perspex cold-chain Rx case, scripted for Blender 5.2 (Cycles).
# Concept by Ron Green. Run:
#   blender -b -P build_rx_case.py -- --state neutral|acted --frames 1-72 --samples 128 --size 1200 [--save]
import bpy, bmesh, math, sys, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(name, default):
    return argv[argv.index(name) + 1] if name in argv else default
STATE = arg("--state", "neutral")
F0, F1 = (int(x) for x in arg("--frames", "1-72").split("-"))
SAMPLES = int(arg("--samples", "128"))
SIZE = int(arg("--size", "1200"))
OUT = arg("--out", os.path.join(os.path.dirname(bpy.data.filepath or __file__), "render", STATE))
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------- reset ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------- helpers ----------
def mat(name, base=(1, 1, 1), rough=0.05, trans=0.0, ior=1.49, metal=0.0, emit=None, estr=0.0, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["IOR"].default_value = ior
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = estr
    return m

def let_light_through(m, tint=(1, 1, 1), amount=1.0):
    """Cycles glass blocks direct light unless caustics are on, which leaves whatever is
    inside it lit only by bounce light (flat and gray). Let shadow rays pass through,
    tinted, so the key light reaches the contents the way it does through real acrylic."""
    nt = m.node_tree; out = nt.nodes["Material Output"]; b = nt.nodes["Principled BSDF"]
    lp = nt.nodes.new("ShaderNodeLightPath"); tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    tr.inputs["Color"].default_value = (*tint, 1)
    mx = nt.nodes.new("ShaderNodeMixShader"); mm = nt.nodes.new("ShaderNodeMath")
    mm.operation = "MULTIPLY"; mm.inputs[1].default_value = amount
    nt.links.new(lp.outputs["Is Shadow Ray"], mm.inputs[0]); nt.links.new(mm.outputs[0], mx.inputs["Fac"])
    nt.links.new(b.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    return m

def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)

def box(name, size, loc, material, bevel=0.03, segs=5, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        m = o.modifiers.new("bevel", "BEVEL"); m.width = bevel; m.segments = segs; m.limit_method = "ANGLE"
    o.data.materials.append(material)
    for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o

def open_shell(name, size, loc, thick, material, bevel, parent):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.active_object; o.name = name; o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    bm = bmesh.new(); bm.from_mesh(o.data)
    top = [f for f in bm.faces if f.normal.z > 0.9]
    bmesh.ops.delete(bm, geom=top, context="FACES"); bm.to_mesh(o.data); bm.free()
    s = o.modifiers.new("solid", "SOLIDIFY"); s.thickness = thick; s.offset = -1
    b = o.modifiers.new("bevel", "BEVEL"); b.width = bevel; b.segments = 6; b.limit_method = "ANGLE"
    o.data.materials.append(material)
    for p in o.data.polygons: p.use_smooth = True
    o.parent = parent
    return o

def cyl(name, r, h, loc, material, parent, bevel=0.01):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=64)
    o = bpy.context.active_object; o.name = name
    m = o.modifiers.new("bevel", "BEVEL"); m.width = bevel; m.segments = 4; m.limit_method = "ANGLE"
    o.data.materials.append(material)
    for p in o.data.polygons: p.use_smooth = True
    o.parent = parent
    return o

# ---------- materials ----------
CHART = srgb("#C9FF00"); INK = srgb("#01051E"); B500 = srgb("#0B1F3A"); B100 = srgb("#E5EDF6")
# v2 (December 19, 2026): neutral acrylic instead of lavender, contents lit through the
# walls, white carton with a printed band, crimped vials with navy flip-off caps.
clear = let_light_through(mat("perspex_clear", base=(0.985, 0.995, 0.995), rough=float(arg("--clear-rough", "0.015")), trans=1.0), (0.97, 0.99, 0.99), 0.92)
frost = let_light_through(mat("perspex_frost", base=(0.96, 0.97, 0.98), rough=0.32, trans=1.0), (0.9, 0.92, 0.94), 0.6)
# Gel packs in Nash blue-300 (#5A7498), not a generic electric blue.
B300 = srgb("#5A7498")
pack = let_light_through(mat("cold_pack", base=tuple(min(1, c * 1.5) for c in B300), rough=0.4, trans=1.0, ior=1.34), (0.5, 0.6, 0.75), 0.5)
amber = let_light_through(mat("vial_amber", base=(0.86, 0.3, 0.02), rough=0.02, trans=1.0, ior=1.52), (0.9, 0.4, 0.05), 0.7)
cap = mat("cap_navy", base=B500, rough=0.38, coat=0.4)
crimp = mat("crimp_alu", base=(0.86, 0.87, 0.89), rough=0.18, metal=1.0)
carton = mat("carton_white", base=(0.93, 0.935, 0.93), rough=0.55)
band = mat("carton_band", base=B500, rough=0.5)
label = mat("label_white", base=(0.95, 0.95, 0.94), rough=0.45)
alu = mat("aluminum", base=(0.8, 0.82, 0.85), rough=0.26, metal=1.0)
display = mat("display_ink", base=INK, rough=0.08, coat=1.0)
if STATE == "acted":
    led = mat("led", base=CHART, rough=0.3, emit=CHART, estr=2.0)
    rimlight = mat("rim_signal", base=CHART, rough=0.3, emit=CHART, estr=1.8)
else:
    led = mat("led", base=srgb("#B1C4DC"), rough=0.3, emit=srgb("#B1C4DC"), estr=0.7)
    rimlight = mat("rim_signal", base=B500, rough=0.5)

# ---------- model ----------
bpy.ops.object.empty_add(location=(0, 0, 0)); root = bpy.context.active_object; root.name = "rx_case"
W, D, H = 1.6, 1.0, 0.86
open_shell("shell", (W, D, H), (0, 0, H / 2), 0.045, clear, 0.07, root)
box("lid", (W + 0.03, D + 0.03, 0.12), (0, 0, H + 0.06), frost, bevel=0.05, parent=root)
box("lid_signal", (W - 0.3, 0.012, 0.018), (0, -(D + 0.03) / 2 - 0.004, H + 0.03), rimlight, bevel=0.006, parent=root)
# handle: two aluminum posts and a bar
for x in (-0.42, 0.42):
    cyl(f"post{x}", 0.03, 0.16, (x, 0, H + 0.2), alu, root)
bpy.ops.mesh.primitive_cylinder_add(radius=0.032, depth=0.9, location=(0, 0, H + 0.29), rotation=(0, math.pi / 2, 0), vertices=48)
hb = bpy.context.active_object; hb.name = "handle_bar"; hb.data.materials.append(alu); hb.parent = root
for p in hb.data.polygons: p.use_smooth = True
# latches
for x in (-0.62, 0.62):
    box(f"latch{x}", (0.14, 0.05, 0.12), (x, -D / 2 - 0.02, H - 0.02), alu, bevel=0.015, parent=root)
# frosted cold packs inside, back and sides
box("pack_back", (W - 0.16, 0.07, H - 0.16), (0, D / 2 - 0.1, H / 2 + 0.02), pack, bevel=0.025, parent=root)
for x in (-1, 1):
    box(f"pack_side{x}", (0.07, D - 0.3, H - 0.16), (x * (W / 2 - 0.1), 0.02, H / 2 + 0.02), pack, bevel=0.025, parent=root)
# contents: carton and two amber vials
box("carton", (0.46, 0.3, 0.58), (-0.28, 0.05, 0.33), carton, bevel=0.012, parent=root)
box("carton_band", (0.466, 0.306, 0.085), (-0.28, 0.05, 0.545), band, bevel=0.006, parent=root)
pale = mat("label_pale", base=B100, rough=0.5); ink = mat("print_ink", base=INK, rough=0.5)
box("carton_label", (0.3, 0.004, 0.16), (-0.28, -0.103, 0.36), pale, bevel=0.002, parent=root)
for j, (wd, z) in enumerate(((0.22, 0.4), (0.16, 0.37), (0.19, 0.34))):
    box(f"carton_print{j}", (wd, 0.003, 0.012), (-0.28 - (0.22 - wd) / 2, -0.106, z), ink, bevel=0, parent=root)
for i, x in enumerate((0.2, 0.44)):
    y = -0.02 + i * 0.12
    cyl(f"vial{i}", 0.1, 0.36, (x, y, 0.23), amber, root, bevel=0.03)
    cyl(f"crimp{i}", 0.104, 0.07, (x, y, 0.44), crimp, root, bevel=0.008)
    cyl(f"cap{i}", 0.096, 0.035, (x, y, 0.49), cap, root, bevel=0.012)
    cyl(f"vlabel{i}", 0.102, 0.11, (x, y, 0.27), label, root, bevel=0.002)
    cyl(f"vstripe{i}", 0.1025, 0.014, (x, y, 0.305), band, root, bevel=0.001)
# temperature display on the front face, with an 8-segment LED bar
box("display", (0.5, 0.03, 0.17), (0.38, -D / 2 - 0.035, 0.2), display, bevel=0.03, parent=root)
for i in range(8):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0.38 - 0.175 + i * 0.05, -D / 2 - 0.052, 0.2))
    l = bpy.context.active_object; l.name = f"led{i}"; l.scale = (0.032, 0.006, 0.07)
    bpy.ops.object.transform_apply(scale=True)
    bv = l.modifiers.new("bevel", "BEVEL"); bv.width = 0.01; bv.segments = 3
    l.data.materials.append(led); l.parent = root

# ---------- floor (shadow catcher) ----------
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0)); fl = bpy.context.active_object
fl.is_shadow_catcher = True
# The camera never sees a shadow catcher, but reflections do. With no material it is a
# lit white sheet, and the front pane mirrored it over everything inside: that was the
# ashy veil. Make it the ink of the page, so the acrylic reflects a dark tabletop.
fl.data.materials.append(mat("floor_ink", base=tuple(c * 3 for c in INK), rough=0.35))

# ---------- lights ----------
def area(name, loc, power, color, size, target=(0, 0, 0.45)):
    bpy.ops.object.light_add(type="AREA", location=loc); L = bpy.context.active_object; L.name = name
    L.data.energy = power; L.data.color = color; L.data.size = size
    d = Vector(target) - Vector(loc); L.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return L
# v2: white key and fill so the brand colors read true; only the rim stays cool (the
# page is ink blue). Tall strip softboxes give the acrylic its bright edges.
area("key", (-3.4, -2.6, 4.4), 1500, (1.0, 0.975, 0.94), 1.8)
area("rim", (3.0, 3.4, 2.6), 650, (0.78, 0.86, 1.0), 2.0)
area("fill", (0.5, -4.5, 0.9), 140, (1.0, 1.0, 1.0), 3.0)
area("top", (0.4, 0.2, 4.0), 260, (1.0, 1.0, 1.0), 3.5)
area("strip_r", (2.8, -0.6, 1.2), 420, (1.0, 1.0, 1.0), 0.35)
area("strip_l", (-2.6, 1.0, 1.4), 340, (0.95, 0.97, 1.0), 0.4)
# The fill sits behind the camera: if the front pane can reflect it, it lays a white veil
# over everything inside (the "ashy" look). Light the contents, never the reflection.
for L in ("fill", "top"):
    bpy.data.objects[L].visible_glossy = False
for L in ("strip_r", "strip_l"):
    o = bpy.data.objects[L]; o.data.shape = "RECTANGLE"; o.data.size, o.data.size_y = 0.3, 2.4

# World: never seen by the camera (transparent film), but it is what the acrylic
# reflects. A dim studio gradient, brighter overhead, instead of flat black.
w = bpy.data.worlds.new("studio"); sc.world = w; w.use_nodes = True
wn = w.node_tree.nodes; wl = w.node_tree.links
tc = wn.new("ShaderNodeTexCoord"); sx = wn.new("ShaderNodeSeparateXYZ"); ramp = wn.new("ShaderNodeValToRGB")
wl.new(tc.outputs["Generated"], sx.inputs[0]); wl.new(sx.outputs["Z"], ramp.inputs["Fac"])
ramp.color_ramp.elements[0].position = 0.45; ramp.color_ramp.elements[0].color = (*[c * 1.5 for c in INK], 1)
ramp.color_ramp.elements[1].position = 0.85; ramp.color_ramp.elements[1].color = (0.32, 0.34, 0.37, 1)
wl.new(ramp.outputs["Color"], wn["Background"].inputs["Color"])
wn["Background"].inputs["Strength"].default_value = 1.0

# ---------- camera ----------
bpy.ops.object.camera_add(location=(0, -5.6, 2.35)); cam = bpy.context.active_object; sc.camera = cam
cam.data.lens = 72
d = Vector((0, 0, 0.5)) - cam.location; cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

# ---------- turntable: -60 to +60 degrees over 72 frames, linear ----------
sc.frame_start, sc.frame_end = 1, 72
root.rotation_euler = (0, 0, math.radians(-60)); root.keyframe_insert("rotation_euler", frame=1)
root.rotation_euler = (0, 0, math.radians(60)); root.keyframe_insert("rotation_euler", frame=72)
for fc in root.animation_data.action.fcurves if hasattr(root.animation_data.action, "fcurves") else []:
    for k in fc.keyframe_points: k.interpolation = "LINEAR"
try:
    for layer in root.animation_data.action.layers:
        for strip in layer.strips:
            for cb in strip.channelbags:
                for fc in cb.fcurves:
                    for k in fc.keyframe_points: k.interpolation = "LINEAR"
except AttributeError:
    pass

# ---------- color management: keep chartreuse hue true ----------
try:
    sc.view_settings.view_transform = "Khronos PBR Neutral"
except TypeError:
    sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"

# debug: --hide name,name renders without those objects (used to diagnose the haze)
for n in arg("--hide", "").split(","):
    if n and n in bpy.data.objects: bpy.data.objects[n].hide_render = True

# ---------- render ----------
r = sc.render
r.engine = "CYCLES"; r.resolution_x = r.resolution_y = SIZE; r.film_transparent = True
r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"
c = sc.cycles
c.samples = SAMPLES; c.use_denoising = "--nodenoise" not in argv; c.max_bounces = 16
c.transmission_bounces = 16; c.transparent_max_bounces = 16; c.glossy_bounces = 8
c.film_transparent_glass = "--opaque-glass" not in argv; c.caustics_reflective = False; c.caustics_refractive = False
try:
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for t in ("OPTIX", "CUDA"):
        try:
            prefs.compute_device_type = t; prefs.get_devices()
            for dv in prefs.devices: dv.use = dv.type == t
            c.device = "GPU"; break
        except TypeError:
            continue
except Exception as e:
    print("GPU setup failed, CPU render:", e)

if "--save" in argv:
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, f"rx_case_{STATE}.blend"))

os.makedirs(OUT, exist_ok=True)
for f in range(F0, F1 + 1):
    sc.frame_set(f)
    r.filepath = os.path.join(OUT, f"{f:03d}.png")
    bpy.ops.render.render(write_still=True)
    print("rendered", r.filepath)
