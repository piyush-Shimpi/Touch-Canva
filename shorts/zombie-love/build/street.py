"""Zombie Part 4: "Can a zombie fall in love?"  Sunny abandoned boulevard (HDRI backdrop + asphalt + props).
Cast: Zombie Yaku (him), Zombie Girl (her), Girl Ch22 (the human on the bench, twist).
Saves build/love.blend. Shots are added by love_shots.py (exec'd at the end)."""
import math
import os
import random
import sys

import bpy  # noqa: I001
import bmesh
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "zombie-survival", "build"))
from lib_assets import (ANIM, LIB, append_polyhaven, degore, hdri_world, import_character, iter_fcurves,  # noqa: E402
                        key_hide, link, load_action, polyhaven_material, set_action, srgb)

random.seed(14)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = 30


def mat(name, color, rough=0.5, **kw):
    m = bpy.data.materials.new(name)
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = srgb(color)
    b.inputs["Roughness"].default_value = rough
    for k, v in kw.items():
        b.inputs[k].default_value = v
    return m


# ---------------------------------------------------------------- world + road
world, wmap = hdri_world("wide_street_01", 1.2, -47)
sun = link(bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN")))
sun.data.energy, sun.data.angle, sun.data.color = 3.2, math.radians(2), (1.0, 0.9, 0.78)
sun.rotation_euler = (math.radians(55), 0, math.radians(-40))
me = bpy.data.meshes.new("Road")
bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=150)
uv = bm.loops.layers.uv.new("UVMap")
for f in bm.faces:
    for lp in f.loops:
        lp[uv].uv = (lp.vert.co.x / 4.0, lp.vert.co.y / 4.0)
bm.to_mesh(me)
bm.free()
me.materials.append(polyhaven_material("asphalt_02"))
link(bpy.data.objects.new("Road", me))

_PH = {}


def place_ph(folder, loc, rotz=0.0, scale=1.0):
    if folder not in _PH:
        objs, _ = append_polyhaven(folder)
        col = bpy.data.collections.new("PH_" + folder)
        for o in objs:
            col.objects.link(o)
        _PH[folder] = col
    inst = link(bpy.data.objects.new(f"{folder}_inst", None))
    inst.instance_type, inst.instance_collection = "COLLECTION", _PH[folder]
    inst.location, inst.rotation_euler.z, inst.scale = loc, math.radians(rotz), (scale, scale, scale)
    return inst


place_ph("concrete_road_barrier", (-3.6, 4.0, 0), 80)
place_ph("covered_car", (4.2, 5.5, 0), 20)
place_ph("metal_trash_can", (-3.0, -1.5, 0), 30)
place_ph("Barrel_01", (3.4, -1.8, 0), 0, 0.9)
for y in (-6, 8, 22):
    place_ph("street_lamp_01", (-4.8, y, 0), 0)
place_ph("utility_box_02", (5.0, 1.0, 0), 270)

# park bench for the human girl (twist)
wood = mat("BenchWood", "#8a5a33", 0.7)
iron = mat("BenchIron", "#2b2b2b", 0.4, Metallic=1.0)
bench = link(bpy.data.objects.new("Bench", None))
bench.location = (4.6, -0.2, 0)
bench.rotation_euler.z = math.radians(-90)
for i, (y, z, sy, sz) in enumerate(((0.0, 0.45, 0.42, 0.04), (0.2, 0.75, 0.04, 0.32))):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, y, z))
    o = bpy.context.active_object
    o.scale = (1.6, sy, sz)
    o.data.materials.append(wood)
    o.parent = bench
for x in (-0.7, 0.7):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 0.05, 0.22))
    o = bpy.context.active_object
    o.scale = (0.05, 0.42, 0.44)
    o.data.materials.append(iron)
    o.parent = bench

# ---------------------------------------------------------------- heart (pops above his head) + brain (X-ray beat)
heart_m = mat("Heart", "#e8002e", 0.3, **{"Emission Color": srgb("#ff0a3c"), "Emission Strength": 0.9})
hme = bpy.data.meshes.new("Heart")
bm = bmesh.new()
pts = []
for i in range(48):                                   # heart outline (classic parametric), extruded
    t = 2 * math.pi * i / 48
    x = 16 * math.sin(t) ** 3
    z = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    pts.append(bm.verts.new((x / 85, 0, z / 85)))
face = bm.faces.new(pts)
ext = bmesh.ops.extrude_face_region(bm, geom=[face])
bmesh.ops.translate(bm, vec=(0, 0.07, 0), verts=[v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)])
bmesh.ops.translate(bm, vec=(0, -0.035, 0), verts=bm.verts)
bm.to_mesh(hme)
bm.free()
hme.materials.append(heart_m)
heart = link(bpy.data.objects.new("Heart", hme))
bv = heart.modifiers.new("bev", "BEVEL")
bv.width, bv.segments = 0.025, 4
heart.modifiers.new("sub", "SUBSURF").levels = 2

# ---------------------------------------------------------------- characters
Z = os.path.join(ANIM, "zombie")
him_root, him, him_meshes, him_walk = import_character(os.path.join(Z, "zombie_walking_yaku.fbx"), 1.82, "Him")
her_root, her, her_meshes, her_kiss = import_character(os.path.join(Z, "zombie_blow_a_kiss_zombiegirl.fbx"), 1.68, "Her")
degore({s.material for o in him_meshes + her_meshes for s in o.material_slots})
A = {"walk": him_walk, "her_kiss": her_kiss,
     "kiss": load_action(os.path.join(Z, "zombie_blow_a_kiss_yaku.fbx")),
     "cry": load_action(os.path.join(Z, "zombie_crying_yaku.fbx")),
     "fall": load_action(os.path.join(Z, "zombie_falling_hit_on_legs_yaku.fbx")),
     "zrun": load_action(os.path.join(Z, "zombie_run_warzombie.fbx")),
     "scream": load_action(os.path.join(Z, "zombie_scream_skeletonzombie.fbx"))}
for a_ in A.values():                       # drop object-level keys (they knock rigs over)
    for lay in a_.layers:
        for st_ in lay.strips:
            for cb in st_.channelbags:
                for fc in [fc for fc in cb.fcurves if not fc.data_path.startswith("pose.")]:
                    cb.fcurves.remove(fc)

exec(open(os.path.join(HERE, "love_shots.py")).read())

r = sc.render
r.engine = "CYCLES"
sc.cycles.samples = 16
sc.cycles.use_adaptive_sampling = True
sc.cycles.adaptive_threshold = 0.05
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4
r.use_motion_blur = True
r.motion_blur_shutter = 0.5
r.resolution_x, r.resolution_y = 1080, 1920
r.use_persistent_data = True
sc.view_settings.view_transform = "AgX"
try:
    sc.view_settings.look = "AgX - Medium High Contrast"
except TypeError:
    pass
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "love.blend"))
print("saved love.blend")
