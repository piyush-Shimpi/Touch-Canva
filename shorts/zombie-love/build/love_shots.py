# exec'd by street.py (shares its globals). Local frame == output frame.


def strip(arm, act_, start, scale=1.0, repeat=1.0, clip=None):
    ad = arm.animation_data or arm.animation_data_create()
    ad.action = None
    tr = ad.nla_tracks.new()
    st = tr.strips.new(act_.name, int(start), act_)
    try:
        st.action_slot = act_.slots[0]
    except (AttributeError, IndexError):
        pass
    if clip:
        st.action_frame_start, st.action_frame_end = clip
    st.scale, st.repeat = scale, repeat
    st.extrapolation = "NOTHING"
    return st


def act(arm, act_, f0, f1, clip=None, speed=1.0, offset=0):
    c0, c1 = clip or tuple(act_.frame_range)
    seg = (c1 - c0) / speed
    return strip(arm, act_, f0 - offset, 1.0 / speed, max(1.0, (f1 - f0 + offset + 2) / seg), clip=(c0, c1))


def cam(name, lens, fstop=None, focus=None):
    c = link(bpy.data.objects.new(name, bpy.data.cameras.new(name)))
    c.data.lens, c.data.sensor_fit, c.data.sensor_height = lens, "VERTICAL", 24
    c.data.clip_start = 0.05
    if fstop:
        c.data.dof.use_dof, c.data.dof.aperture_fstop = True, fstop
        c.data.dof.focus_object = focus
    return c


def ck(c, f, loc, tgt):
    c.location = loc
    c.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    c.keyframe_insert("location", frame=f)
    c.keyframe_insert("rotation_euler", frame=f)


def sm(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def camshot(name, lens, f0, f1, p0, p1, t0, t1, fstop=None, focus=None):
    c = cam(name, lens, fstop, focus)
    for f, k in ((f0, 0.0), (f1, 1.0)):
        kk = sm(k)
        ck(c, f, Vector(p0).lerp(Vector(p1), kk), Vector(t0).lerp(Vector(t1), kk))
    return c


def keyloc(ob, f, loc, rz=None):
    ob.location = loc
    ob.keyframe_insert("location", frame=f)
    if rz is not None:
        ob.rotation_euler.z = rz
        ob.keyframe_insert("rotation_euler", frame=f)


def constant(ob):
    if ob.animation_data and ob.animation_data.action:
        for fc in iter_fcurves(ob.animation_data.action):
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"


FACE_PX, FACE_NX = math.radians(90), math.radians(-90)
HIM0, HER0 = Vector((-0.8, 0.0, 0.0)), Vector((1.4, 0.9, 0.0))

# ---------------------------------------------------------------- S01 hook (1-45): eyes lock, heart pops (frame 1)
keyloc(him_root, -60, HIM0, FACE_PX + 0.25)
keyloc(her_root, -60, HER0, FACE_NX - 0.35)
act(him, A["kiss"], -30, 45.6, clip=(1, 40), speed=0.75)
act(her, A["her_kiss"], -30, 104, clip=(1, 60), speed=0.6)
HEAD = HIM0 + Vector((0.05, 0, 2.28))
heart.location = HEAD
for f, s_ in ((-60, 0.15), (0, 0.15), (3, 1.3), (6, 0.95), (8, 1.0)):
    heart.scale = (s_, s_, s_)
    heart.keyframe_insert("scale", frame=f)
for k in range(1, 7):                                  # BA-DUMP pulses
    f0 = 8 + k * 15
    for f, s_ in ((f0, 1.0), (f0 + 2, 1.18), (f0 + 4, 1.0), (f0 + 6, 1.1), (f0 + 9, 1.0)):
        heart.scale = (s_, s_, s_)
        heart.keyframe_insert("scale", frame=f)
key_hide(heart, ((-60, True), (0.6, False), (104, True)))
heart.rotation_euler.z = math.radians(-6)

camshot("Cam_S01", 20, -30, 45, (0.25, -5.0, 0.95), (0.25, -4.4, 1.05), (0.3, 0.5, 1.45), (0.3, 0.5, 1.5))

# ---------------------------------------------------------------- S02 (46-103): he blows her a kiss, heart pounding
act(him, A["kiss"], 46, 104, clip=(38, 110), speed=1.15)
camshot("Cam_S02", 35, 46, 103, (0.9, -1.7, 1.6), (0.75, -1.45, 1.62), (-0.75, 0.1, 1.55), (-0.75, 0.1, 1.6))
for f, loc in ((45.6, HEAD + Vector((0.42, -0.1, -0.3))),):
    heart.location = loc
    heart.keyframe_insert("location", frame=f)
heart.location = HEAD
heart.keyframe_insert("location", frame=-60)
for fc in iter_fcurves(heart.animation_data.action):
    if fc.data_path == "location":
        for kp in fc.keyframe_points:
            kp.interpolation = "CONSTANT"
sc.camera = bpy.data.objects["Cam_S01"]
sc.frame_start, sc.frame_end = 1, 103
