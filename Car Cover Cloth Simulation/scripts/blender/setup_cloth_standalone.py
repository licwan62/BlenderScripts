"""Apply a self-contained 90-frame sew-expand-fit car-cover preset.

Usage in Blender:
1. Open the Scripting workspace and create a new Text block.
2. Paste this entire file into the Text Editor.
3. Select one or more 50 mm cloth mesh objects in Object Mode.
4. Run Script, clear any old Cloth bake, then simulate frames 1 through 90.

This file deliberately has no project imports and reads no JSON, so saving it
inside a .blend file is enough to reproduce the preset.
"""

import bpy


# ============================================================
# EMBEDDED PRESET: Blender_Denim_SewExpand_90F_V13
# Assumptions:
# - 1 Blender Unit = 1 metre
# - Average cloth mesh edge length is approximately 50 mm
# - HEM drag becomes a weak downward/outward positional hold for final Fit;
#   radial expansion is fully released by frame 90
# ============================================================

PRESET_NAME = "Blender_Denim_SewExpand_90F_V13"
MATERIAL_PRESET_NAME = "Blender Default Denim"
MESH_EDGE_TARGET_MM = 50.0
SIMULATION_END_OFFSET = 89

QUALITY_STEPS = 12
TIME_SCALE = 1.5
MASS_PER_VERTEX = 1.0
AIR_DAMPING = 1.0

TENSION_STIFFNESS = 40.0
COMPRESSION_STIFFNESS = 40.0
SHEAR_STIFFNESS = 40.0
BENDING_STIFFNESS = 10.0
BENDING_MODEL = "ANGULAR"

TENSION_DAMPING = 25.0
COMPRESSION_DAMPING = 25.0
SHEAR_DAMPING = 25.0
BENDING_DAMPING = 0.5

ENABLE_SEWING = True
SEWING_FORCE_START = 2.0
MAX_SEWING_FORCE = 20.0
SEWING_RAMP_START = 0
SEWING_RAMP_END = 24
SEWING_GRAVITY_FACTOR = 0.0
GRAVITY_RAMP_START = 20
GRAVITY_RAMP_END = 30

ENABLE_OBJECT_COLLISION = True
COLLISION_QUALITY = 12
OBJECT_COLLISION_DISTANCE_MM = 10.0
OBJECT_COLLISION_FRICTION = 1.5

ENABLE_SELF_COLLISION = True
SELF_COLLISION_DISTANCE_MM = 2.5
SELF_COLLISION_FRICTION = 0.5

PIN_GROUP_NAME = "PIN_ROOF"
PIN_STIFFNESS = 0.25
PIN_VERTEX_WEIGHT = 0.25
ENABLE_ROOF_PIN_DURING_SIMULATION = True

SHADE_SMOOTH = True
ENABLE_DISPLAY_SUBSURF = True
DISPLAY_SUBSURF_LEVELS = 1
DISPLAY_SUBSURF_RENDER_LEVELS = 2

# HEM_REAR-only downward drag. Wind and Force fields cannot be filtered by a
# cloth vertex group, so the guide uses a shape-key target plus a staged
# soft Cloth pin. The target moves every HEM_REAR vertex away from the cover
# center and down, so its active target does not point into collision recesses.
ENABLE_REAR_DRAG = True
REAR_DRAG_GROUP_NAME = "HEM_REAR"
REAR_DRAG_PIN_GROUP_NAME = "CC_REAR_DRAG_PIN"
REAR_DRAG_WEIGHT_GROUP_NAME = "CC_REAR_DRAG_WEIGHT"
REAR_DRAG_MIX_MODIFIER_NAME = "CC Rear Drag Weight"
REAR_DRAG_SHAPE_KEY_NAME = "CC_REAR_DRAG_TARGET"
REAR_DRAG_DISTANCE_MM = 450.0
REAR_DRAG_OUTWARD_MM = 150.0
REAR_DRAG_PIN_STIFFNESS = 1.0
REAR_DRAG_VERTEX_WEIGHT = 1.0
# Keep the HEM target below/outside its Basis position after the active pull.
# Returning this to 0 makes the residual Cloth pin pull the hem upward again.
REAR_DRAG_SUSTAIN_FACTOR = 1.0
# Blender internally evaluates Cloth goal weight as vertex_weight ** 4. A
# seemingly strong 0.75 group weight is therefore only about 0.316 in the
# solver. Keep the selected HEM at weight 1.0 once the target is fully active.
REAR_DRAG_SUSTAIN_PIN_FACTOR = 1.0
REAR_DRAG_RELEASE_VERTEX_WEIGHT = 0.005
MAX_SAFE_REAR_DRAG_DISTANCE_MM = 500.0
MAX_SAFE_REAR_DRAG_OUTWARD_MM = 300.0

# Names from V7/V8 are retained only so rerunning V9 can stop and hide the old
# generated rear Wind fields rather than allowing both guides to act at once.
LEGACY_REAR_PULL_OBJECT_PREFIX = "CC_REAR_PULL_"

# V13 keeps the broad TOP Wind disabled. This cleanup path makes rerunning the
# script disable old V7/V8
# TOP Wind objects already stored in the .blend file.
ENABLE_TOP_DOWN_GUIDE = False
TOP_DOWN_OBJECT_PREFIX = "CC_TOP_DOWN_"
TOP_PANEL_GROUP_NAMES = ("PANEL_TOP", "TOP")
TOP_DOWN_HEIGHT_MM = 450.0
TOP_DOWN_STRENGTH = 120.0
TOP_DOWN_MIN_DISTANCE_MM = 150.0
TOP_DOWN_MAX_DISTANCE_MM = 1300.0
TOP_DOWN_FALLOFF_POWER = 0.5
TOP_DOWN_RAMP_END = 1
TOP_DOWN_HOLD_END = 3
TOP_DOWN_RELEASE_END = 5

# Staged expansion fields. Five bounded radial Force effectors are placed
# along the cloth object's longest horizontal axis. They expand the open cover
# without relying on closed-volume Cloth Pressure. V13 retains a bounded
# sustain force until final release so the open cover does not collapse after
# the initial expansion stage.
ENABLE_STAGED_EXPANSION = True
REQUIRE_PIN_FOR_EXPANSION = True
EXPANSION_CENTER_OBJECT_NAME = "COVER_AIR_CENTER"
EXPANSION_OBJECT_PREFIX = "CC_EXPAND_"
EXPANSION_FIELD_COUNT = 5
EXPANSION_AXIS_SPREAD = 0.42
EXPANSION_HEIGHT_FACTOR = 0.45
# Denim has 8.33 times the old 0.12 vertex mass. Scale the force accordingly,
# then add a modest margin so the heavier material opens under broad tension.
# A longer ramp avoids converting the stronger force into high-frequency folds.
EXPANSION_STRENGTH = 8.0
EXPANSION_SUSTAIN_STRENGTH = 1.0
EXPANSION_MIN_DISTANCE_MM = 250.0
EXPANSION_MAX_DISTANCE_MM = 1600.0
EXPANSION_FALLOFF_POWER = 1.0

# Stage offsets are relative to Scene Start. Sewing receives a 25-frame head
# start so radial expansion does not pull matched seam edges apart. With the
# usual frame_start=1, expansion begins at frame 26 and final Fit ends at 90.
EXPANSION_RAMP_START = 25
EXPANSION_RAMP_END = 39
EXPANSION_HOLD_END = 54
EXPANSION_SUSTAIN_START = 69
EXPANSION_RELEASE_START = 74
EXPANSION_RELEASE_END = 89

REAR_DRAG_RAMP_START = 44
REAR_DRAG_RAMP_END = 54
REAR_DRAG_HOLD_END = 74
REAR_DRAG_RELEASE_END = 81
REAR_DRAG_SUSTAIN_END = 89

# Print one compact line per evaluated frame so the active guide forces can be
# checked in Blender's System Console while playing or baking the simulation.
ENABLE_FORCE_STAGE_LOG = True

# Base-mesh seam length diagnostics. Lengths are measured from connected mesh
# edges in world space before simulation, so loose sewing connector edges do
# not inflate either seam path.
SEAM_LENGTH_COMPARE_PAIRS = (
    ("SEAM_TOP_LEFT", "SEAM_LEFT_TOP"),
    ("SEAM_TOP_RIGHT", "SEAM_RIGHT_TOP"),
)
SEAM_LENGTH_WARN_PERCENT = 10.0


def get_or_create_cloth_modifier(obj):
    """Return the first Cloth modifier, creating one when necessary."""

    for modifier in obj.modifiers:
        if modifier.type == "CLOTH":
            return modifier

    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    return obj.modifiers.new(name="Blender Denim Cloth", type="CLOTH")


def get_or_create_display_subsurf(obj):
    """Create a post-Cloth subdivision modifier used only for presentation."""

    modifier_name = "CC Display Smooth"
    modifier = obj.modifiers.get(modifier_name)
    if modifier is not None and modifier.type != "SUBSURF":
        modifier = None
    if modifier is None:
        modifier = obj.modifiers.new(name=modifier_name, type="SUBSURF")

    modifier.subdivision_type = "CATMULL_CLARK"
    modifier.levels = DISPLAY_SUBSURF_LEVELS
    modifier.render_levels = DISPLAY_SUBSURF_RENDER_LEVELS
    modifier.show_viewport = True
    modifier.show_render = True

    # The display modifier must evaluate after Cloth and must never affect the
    # physical solve. Fit analysis should inspect the mesh before this modifier.
    current_index = obj.modifiers.find(modifier.name)
    last_index = len(obj.modifiers) - 1
    if current_index != last_index:
        obj.modifiers.move(current_index, last_index)
    return modifier


def vertex_group_world_centroid(obj, group_name):
    """Return a semantic vertex group's world centroid, or None when missing."""

    group = obj.vertex_groups.get(group_name)
    if group is None:
        return None

    points = []
    for vertex in obj.data.vertices:
        if any(item.group == group.index and item.weight > 0.001 for item in vertex.groups):
            points.append(obj.matrix_world @ vertex.co)

    if not points:
        return None

    centroid = points[0].copy()
    for point in points[1:]:
        centroid += point
    centroid /= len(points)
    return centroid


def vertex_group_world_points(obj, group_name):
    """Return all weighted group vertices in world space."""

    group = obj.vertex_groups.get(group_name)
    if group is None:
        return []
    return [
        obj.matrix_world @ vertex.co
        for vertex in obj.data.vertices
        if any(
            item.group == group.index and item.weight > 0.001
            for item in vertex.groups
        )
    ]


def vertex_group_connected_length(obj, group_name):
    """Measure connected, non-sewing mesh edges inside a seam vertex group."""

    group = obj.vertex_groups.get(group_name)
    if group is None:
        return None
    members = {
        vertex.index
        for vertex in obj.data.vertices
        if any(
            item.group == group.index and item.weight > 0.001
            for item in vertex.groups
        )
    }
    if len(members) < 2:
        return None

    total = 0.0
    for edge in obj.data.edges:
        index_a, index_b = edge.vertices
        if index_a not in members or index_b not in members:
            continue
        if getattr(edge, "is_loose", False):
            continue
        point_a = obj.matrix_world @ obj.data.vertices[index_a].co
        point_b = obj.matrix_world @ obj.data.vertices[index_b].co
        total += (point_a - point_b).length
    return total if total > 0.0 else None


def report_sewing_preflight(obj):
    """Print connector count and paired seam-length differences."""

    loose_count = sum(
        1 for edge in obj.data.edges if getattr(edge, "is_loose", False)
    )
    obj["cloth_loose_sewing_edge_count"] = loose_count
    print(f"  [CC SEAM] loose sewing edges={loose_count}")
    if ENABLE_SEWING and loose_count == 0:
        print("  [CC SEAM WARNING] 没有 loose edges；Sewing Springs 不会产生拉力。")

    for name_a, name_b in SEAM_LENGTH_COMPARE_PAIRS:
        length_a = vertex_group_connected_length(obj, name_a)
        length_b = vertex_group_connected_length(obj, name_b)
        if length_a is None or length_b is None:
            print(f"  [CC SEAM WARNING] 无法测量 {name_a} <-> {name_b}")
            continue
        difference = abs(length_a - length_b) / max(length_a, length_b)
        level = "WARNING" if difference * 100.0 > SEAM_LENGTH_WARN_PERCENT else "OK"
        print(
            f"  [CC SEAM {level}] {name_a}={length_a * 1000.0:.1f} mm, "
            f"{name_b}={length_b * 1000.0:.1f} mm, diff={difference:.1%}"
        )


def create_force_field_object(name, location):
    """Create a real Blender Force effector and restore object selection."""

    selected_before = list(bpy.context.selected_objects)
    active_before = bpy.context.view_layer.objects.active

    try:
        bpy.ops.object.select_all(action="DESELECT")
        bpy.ops.object.effector_add(
            type="FORCE",
            location=location,
        )
        field_object = bpy.context.object
        if field_object is None or field_object.field is None:
            raise RuntimeError("Blender 未能创建 Force Field 对象。")
        field_object.name = name
        field_object["car_cover_generated_effector"] = True
        return field_object
    finally:
        bpy.ops.object.select_all(action="DESELECT")
        for selected_object in selected_before:
            if bpy.context.view_layer.objects.get(selected_object.name) is not None:
                selected_object.select_set(True)
        if (
            active_before is not None
            and bpy.context.view_layer.objects.get(active_before.name) is not None
        ):
            bpy.context.view_layer.objects.active = active_before


def get_or_create_force_field_object(name, location):
    """Return a valid generated Force effector, replacing invalid empties."""

    field_object = bpy.data.objects.get(name)
    if field_object is not None and field_object.field is None:
        bpy.data.objects.remove(field_object, do_unlink=True)
        field_object = None
    if field_object is None:
        field_object = create_force_field_object(name, location)
    if field_object.field is None:
        raise RuntimeError(
            f"{field_object.name} 不是有效的 Force Field；请删除后重新运行脚本。"
        )
    return field_object


def disable_generated_field(field_object):
    """Stop and hide one generated field without deleting user scene data."""

    if field_object is None or not field_object.get(
        "car_cover_generated_effector",
        False,
    ):
        return False

    field_object.animation_data_clear()
    for property_name in (
        "car_cover_force_schedule",
        "car_cover_force_frames",
        "car_cover_force_strengths",
    ):
        if property_name in field_object:
            del field_object[property_name]
    if field_object.field is not None:
        field_object.field.strength = 0.0
    field_object.hide_set(True)
    return True


def scheduled_strength(frames, strengths, frame):
    """Evaluate a piecewise-linear force schedule without an Action."""

    if not frames:
        return 0.0
    if frame <= frames[0]:
        return strengths[0]
    if frame >= frames[-1]:
        return strengths[-1]

    for index in range(1, len(frames)):
        frame_a = frames[index - 1]
        frame_b = frames[index]
        if frame <= frame_b:
            if frame_b == frame_a:
                return strengths[index]
            factor = (frame - frame_a) / (frame_b - frame_a)
            return strengths[index - 1] + factor * (
                strengths[index] - strengths[index - 1]
            )
    return strengths[-1]


def car_cover_force_stage_handler(scene, depsgraph=None):
    """Update generated force fields without Blender Action dependencies."""

    for field_object in bpy.data.objects:
        if not field_object.get("car_cover_force_schedule", False):
            continue
        if field_object.field is None:
            continue
        frames = list(field_object.get("car_cover_force_frames", ()))
        strengths = list(field_object.get("car_cover_force_strengths", ()))
        if len(frames) != len(strengths) or not frames:
            continue
        field_object.field.strength = scheduled_strength(
            frames,
            strengths,
            scene.frame_current,
        )

    log_force_stage(scene)


_LAST_FORCE_LOG_KEY = None


def log_force_stage(scene):
    """Print one compact, deduplicated summary of the current force stage."""

    global _LAST_FORCE_LOG_KEY
    if not ENABLE_FORCE_STAGE_LOG:
        return

    frame = float(scene.frame_current)
    log_key = (scene.as_pointer(), frame)
    if log_key == _LAST_FORCE_LOG_KEY:
        return
    _LAST_FORCE_LOG_KEY = log_key

    frames = staged_frames()
    sewing = scheduled_strength(
        [frames["sewing_ramp_start"], frames["sewing_ramp_end"]],
        [SEWING_FORCE_START, MAX_SEWING_FORCE],
        frame,
    ) if ENABLE_SEWING else 0.0
    gravity = scheduled_strength(
        [frames["gravity_ramp_start"], frames["gravity_ramp_end"]],
        [SEWING_GRAVITY_FACTOR, 1.0],
        frame,
    )
    expansion = scheduled_strength(
        [
            frames["expand_ramp_start"],
            frames["expand_ramp_end"],
            frames["expand_hold_end"],
            frames["expand_sustain_start"],
            frames["expand_release_start"],
            frames["expand_release_end"],
        ],
        [
            0.0,
            EXPANSION_STRENGTH,
            EXPANSION_STRENGTH,
            EXPANSION_SUSTAIN_STRENGTH,
            EXPANSION_SUSTAIN_STRENGTH,
            0.0,
        ],
        frame,
    ) if ENABLE_STAGED_EXPANSION else 0.0

    if not ENABLE_REAR_DRAG:
        print(
            f"[CC FORCE] F{scene.frame_current:03d} phase=FIT "
            f"sew={sewing:.2f} gravity={gravity:.2f} "
            f"expand={expansion:.2f} hem=OFF"
        )
        return

    hem_target = scheduled_strength(
        [
            frames["drag_ramp_start"],
            frames["drag_ramp_end"],
            frames["drag_release_end"],
            frames["drag_sustain_end"],
        ],
        [0.0, 1.0, 1.0, REAR_DRAG_SUSTAIN_FACTOR],
        frame,
    )
    hem_activity = scheduled_strength(
        [
            frames["drag_ramp_start"],
            frames["drag_ramp_end"],
            frames["drag_hold_end"],
            frames["drag_release_end"],
        ],
        [0.0, 1.0, 1.0, REAR_DRAG_SUSTAIN_PIN_FACTOR],
        frame,
    )
    # Cloth raises vertex-group goal weights to the fourth power internally.
    # Fourth-root compensation makes the effective goal follow the linear
    # stage activity instead of remaining almost zero for most of the ramp.
    hem_mix = hem_activity ** 0.25 if hem_activity > 0.0 else 0.0
    pin_stiffness = PIN_STIFFNESS + (
        REAR_DRAG_PIN_STIFFNESS - PIN_STIFFNESS
    ) * hem_activity
    hem_weight_scale = min(
        1.0,
        REAR_DRAG_RELEASE_VERTEX_WEIGHT
        + REAR_DRAG_VERTEX_WEIGHT * hem_mix,
    )
    hem_goal_effective = hem_weight_scale ** 4

    if frame <= frames["sewing_ramp_end"]:
        phase = "SEW"
    elif frame < frames["drag_ramp_start"]:
        phase = "EXPAND"
    elif frame <= frames["drag_ramp_end"]:
        phase = "HEM_RAMP"
    elif REAR_DRAG_SUSTAIN_PIN_FACTOR >= 0.999:
        phase = "HEM_LOCK"
    elif frame <= frames["drag_hold_end"]:
        phase = "HEM_HOLD"
    elif frame <= frames["drag_release_end"]:
        phase = "HEM_SOFTEN"
    elif frame <= frames["drag_sustain_end"]:
        phase = "FINALIZE"
    else:
        phase = "FIT_HOLD"

    print(
        f"[CC FORCE] F{scene.frame_current:03d} phase={phase} "
        f"sew={sewing:.2f} gravity={gravity:.2f} expand={expansion:.2f} "
        f"hemTarget={hem_target:.2f} hemMix={hem_mix:.2f} "
        f"hemWmax={hem_weight_scale:.3f} goalEff={hem_goal_effective:.3f} "
        f"pinK={pin_stiffness:.2f} "
        f"hemMove={REAR_DRAG_OUTWARD_MM:g}out/"
        f"{REAR_DRAG_DISTANCE_MM:g}down-mm"
    )


def ensure_force_stage_handler():
    """Register exactly one current-version frame handler."""

    handlers = bpy.app.handlers.frame_change_pre
    for handler in list(handlers):
        if getattr(handler, "car_cover_force_stage_handler", False):
            handlers.remove(handler)
    car_cover_force_stage_handler.car_cover_force_stage_handler = True
    handlers.append(car_cover_force_stage_handler)


def animate_field_strength(field_object, keyed_strengths):
    """Store a linear schedule evaluated by a frame handler, not an Action."""

    # Remove V5/V6 Action data that can trigger RIGIDBODY_REBUILD dependency
    # errors for force-field empties in Blender 5.x.
    field_object.animation_data_clear()

    ordered = sorted((float(frame), float(value)) for frame, value in keyed_strengths)
    field_object["car_cover_force_schedule"] = True
    field_object["car_cover_force_frames"] = [item[0] for item in ordered]
    field_object["car_cover_force_strengths"] = [item[1] for item in ordered]

    ensure_force_stage_handler()
    car_cover_force_stage_handler(bpy.context.scene)


def staged_frames():
    """Return absolute stage frames derived from the scene start frame."""

    start = bpy.context.scene.frame_start
    return {
        "start": start,
        "top_down_ramp_end": start + TOP_DOWN_RAMP_END,
        "top_down_hold_end": start + TOP_DOWN_HOLD_END,
        "top_down_release_end": start + TOP_DOWN_RELEASE_END,
        "sewing_ramp_start": start + SEWING_RAMP_START,
        "sewing_ramp_end": start + SEWING_RAMP_END,
        "gravity_ramp_start": start + GRAVITY_RAMP_START,
        "gravity_ramp_end": start + GRAVITY_RAMP_END,
        "expand_ramp_start": start + EXPANSION_RAMP_START,
        "expand_ramp_end": start + EXPANSION_RAMP_END,
        "expand_hold_end": start + EXPANSION_HOLD_END,
        "expand_sustain_start": start + EXPANSION_SUSTAIN_START,
        "expand_release_start": start + EXPANSION_RELEASE_START,
        "expand_release_end": start + EXPANSION_RELEASE_END,
        "drag_ramp_start": start + REAR_DRAG_RAMP_START,
        "drag_ramp_end": start + REAR_DRAG_RAMP_END,
        "drag_hold_end": start + REAR_DRAG_HOLD_END,
        "drag_release_end": start + REAR_DRAG_RELEASE_END,
        "drag_sustain_end": start + REAR_DRAG_SUSTAIN_END,
    }


def configure_sewing_force_driver(obj, modifier):
    """Ramp sewing force gradually and keep it at a bounded final value."""

    settings = modifier.settings
    settings.driver_remove("sewing_force_max")
    if not ENABLE_SEWING:
        settings.sewing_force_max = 0.0
        return "disabled"
    if not (0.0 < SEWING_FORCE_START <= MAX_SEWING_FORCE):
        raise RuntimeError(
            "SEWING_FORCE_START 必须大于 0 且不高于 MAX_SEWING_FORCE。"
        )

    frames = staged_frames()
    ramp_start = float(frames["sewing_ramp_start"])
    ramp_end = float(frames["sewing_ramp_end"])
    if ramp_end <= ramp_start:
        settings.sewing_force_max = MAX_SEWING_FORCE
        return f"constant {MAX_SEWING_FORCE:g}"

    driver = settings.driver_add("sewing_force_max").driver
    driver.type = "SCRIPTED"
    driver.expression = (
        f"{SEWING_FORCE_START:g}+"
        f"{MAX_SEWING_FORCE - SEWING_FORCE_START:g}*"
        f"max(0.0,min(1.0,(frame-{ramp_start:g})/"
        f"{ramp_end - ramp_start:g}))"
    )
    obj["cloth_sewing_force_start"] = SEWING_FORCE_START
    obj["cloth_sewing_force"] = MAX_SEWING_FORCE
    return (
        f"{SEWING_FORCE_START:g} -> {MAX_SEWING_FORCE:g} "
        f"by frame {ramp_end:g}"
    )


def configure_gravity_driver(modifier):
    """Hold gravity off for seam matching, then ramp it in smoothly."""

    effector_weights = getattr(modifier.settings, "effector_weights", None)
    if effector_weights is None:
        return "unavailable"

    frames = staged_frames()
    ramp_start = float(frames["gravity_ramp_start"])
    ramp_end = float(frames["gravity_ramp_end"])
    effector_weights.driver_remove("gravity")
    driver = effector_weights.driver_add("gravity").driver
    driver.type = "SCRIPTED"
    driver.expression = (
        f"{SEWING_GRAVITY_FACTOR:g}+"
        f"{1.0 - SEWING_GRAVITY_FACTOR:g}*"
        f"max(0.0,min(1.0,(frame-{ramp_start:g})/"
        f"{ramp_end - ramp_start:g}))"
    )
    return (
        f"{SEWING_GRAVITY_FACTOR:g} -> 1 by frame {ramp_end:g}"
    )


def cloth_world_bounds(obj):
    """Return base-mesh world bounds and spans for expansion placement."""

    points = [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]
    if not points:
        raise RuntimeError(f"{obj.name} 没有可用于定位展开力场的顶点。")

    minimum = points[0].copy()
    maximum = points[0].copy()
    for point in points[1:]:
        minimum.x = min(minimum.x, point.x)
        minimum.y = min(minimum.y, point.y)
        minimum.z = min(minimum.z, point.z)
        maximum.x = max(maximum.x, point.x)
        maximum.y = max(maximum.y, point.y)
        maximum.z = max(maximum.z, point.z)
    return minimum, maximum


def semantic_top_group_names(obj):
    """Return explicit groups that identify TOP without spatial guessing."""

    names = []
    for group in obj.vertex_groups:
        name = group.name
        is_named_panel = name in TOP_PANEL_GROUP_NAMES
        is_legacy_top_seam = name.startswith("SEAM_TOP_")
        parts = name.split("_")
        sewing_id = parts[0] if parts else ""
        is_semantic_top_seam = (
            len(parts) >= 2
            and sewing_id.startswith("S")
            and sewing_id[1:].isdigit()
            and parts[1] == "TOP"
            and not name.endswith(("_A", "_B"))
        )
        if is_named_panel or is_legacy_top_seam or is_semantic_top_seam:
            names.append(name)
    return names


def vertex_groups_world_centroid(obj, group_names):
    """Return the world centroid of the union of explicit vertex groups."""

    group_indices = {
        obj.vertex_groups[name].index
        for name in group_names
        if obj.vertex_groups.get(name) is not None
    }
    points = []
    for vertex in obj.data.vertices:
        if any(
            item.group in group_indices and item.weight > 0.001
            for item in vertex.groups
        ):
            points.append(obj.matrix_world @ vertex.co)

    if not points:
        return None
    centroid = points[0].copy()
    for point in points[1:]:
        centroid += point
    centroid /= len(points)
    return centroid


def configure_top_down_guide(obj):
    """Create a temporary downward Wind above the explicitly named TOP."""

    if not ENABLE_TOP_DOWN_GUIDE:
        old_name = str(
            obj.get(
                "cloth_top_down_object",
                f"{TOP_DOWN_OBJECT_PREFIX}{obj.name}",
            )
        )
        old_object = bpy.data.objects.get(old_name)
        cleared = disable_generated_field(old_object)
        obj["cloth_top_down_object"] = ""
        return None, "disabled; old field cleared" if cleared else "disabled"

    top_groups = semantic_top_group_names(obj)
    top_center = vertex_groups_world_centroid(obj, top_groups)
    if top_center is None:
        return None, "missing PANEL_TOP / Sxxx_TOP / SEAM_TOP_* groups"

    location = top_center.copy()
    location.z += TOP_DOWN_HEIGHT_MM / 1000.0
    field_name = f"{TOP_DOWN_OBJECT_PREFIX}{obj.name}"
    field_object = get_or_create_force_field_object(field_name, location)
    field_object.location = location
    field_object.rotation_euler = (3.141592653589793, 0.0, 0.0)
    field_object.empty_display_type = "CIRCLE"
    field_object.empty_display_size = 0.18
    field_object.show_in_front = True

    field = field_object.field
    field.type = "WIND"
    field.shape = "PLANE"
    field.apply_to_location = True
    field.apply_to_rotation = False
    field.falloff_type = "SPHERE"
    field.falloff_power = TOP_DOWN_FALLOFF_POWER
    field.use_min_distance = True
    field.distance_min = TOP_DOWN_MIN_DISTANCE_MM / 1000.0
    field.use_max_distance = True
    field.distance_max = TOP_DOWN_MAX_DISTANCE_MM / 1000.0

    frames = staged_frames()
    animate_field_strength(
        field_object,
        [
            (frames["start"], 0.0),
            (frames["top_down_ramp_end"], TOP_DOWN_STRENGTH),
            (frames["top_down_hold_end"], TOP_DOWN_STRENGTH),
            (frames["top_down_release_end"], 0.0),
        ],
    )

    obj["cloth_top_down_object"] = field_object.name
    obj["cloth_top_down_groups"] = ",".join(top_groups)
    obj["cloth_top_down_peak_strength"] = TOP_DOWN_STRENGTH
    return field_object, f"ready from {', '.join(top_groups)}"


def configure_expansion_fields(obj, has_pin):
    """Create bounded radial fields that unfold and weakly sustain the cover."""

    if not ENABLE_STAGED_EXPANSION:
        old_names = {
            f"{EXPANSION_OBJECT_PREFIX}{index + 1}_{obj.name}"
            for index in range(EXPANSION_FIELD_COUNT)
        }
        stored_names = str(obj.get("cloth_expansion_objects", ""))
        old_names.update(name for name in stored_names.split(",") if name)

        cleared = 0
        for field_name in old_names:
            field_object = bpy.data.objects.get(field_name)
            if field_object is None:
                continue
            field_object.animation_data_clear()
            for property_name in (
                "car_cover_force_schedule",
                "car_cover_force_frames",
                "car_cover_force_strengths",
            ):
                if property_name in field_object:
                    del field_object[property_name]
            if field_object.field is not None:
                field_object.field.strength = 0.0
            field_object.hide_set(True)
            cleared += 1

        obj["cloth_expansion_objects"] = ""
        return [], f"disabled; cleared {cleared} old fields"
    if REQUIRE_PIN_FOR_EXPANSION and not has_pin:
        return [], f"missing {PIN_GROUP_NAME}"

    minimum, maximum = cloth_world_bounds(obj)
    span_x = maximum.x - minimum.x
    span_y = maximum.y - minimum.y
    span_z = maximum.z - minimum.z

    marker = bpy.data.objects.get(EXPANSION_CENTER_OBJECT_NAME)
    if marker is not None:
        center = marker.matrix_world.translation.copy()
        placement_source = EXPANSION_CENTER_OBJECT_NAME
    else:
        center = minimum.copy()
        center.x = (minimum.x + maximum.x) * 0.5
        center.y = (minimum.y + maximum.y) * 0.5
        center.z = minimum.z + span_z * EXPANSION_HEIGHT_FACTOR
        placement_source = "cloth bounds"

    use_x_axis = span_x >= span_y
    length_span = span_x if use_x_axis else span_y
    frames = staged_frames()
    fields = []

    for index in range(EXPANSION_FIELD_COUNT):
        fraction = 0.0
        if EXPANSION_FIELD_COUNT > 1:
            fraction = (index / (EXPANSION_FIELD_COUNT - 1)) * 2.0 - 1.0

        location = center.copy()
        offset = fraction * length_span * EXPANSION_AXIS_SPREAD
        if use_x_axis:
            location.x += offset
        else:
            location.y += offset

        field_name = f"{EXPANSION_OBJECT_PREFIX}{index + 1}_{obj.name}"
        field_object = get_or_create_force_field_object(field_name, location)
        field_object.hide_set(False)
        field_object.location = location
        field_object.empty_display_type = "SPHERE"
        field_object.empty_display_size = 0.16
        field_object.show_in_front = True

        field = field_object.field
        field.type = "FORCE"
        field.shape = "POINT"
        field.apply_to_location = True
        field.apply_to_rotation = False
        field.falloff_type = "SPHERE"
        field.falloff_power = EXPANSION_FALLOFF_POWER
        field.use_min_distance = True
        field.distance_min = EXPANSION_MIN_DISTANCE_MM / 1000.0
        field.use_max_distance = True
        field.distance_max = EXPANSION_MAX_DISTANCE_MM / 1000.0

        animate_field_strength(
            field_object,
            [
                (frames["start"], 0.0),
                (frames["expand_ramp_start"], 0.0),
                (frames["expand_ramp_end"], EXPANSION_STRENGTH),
                (frames["expand_hold_end"], EXPANSION_STRENGTH),
                (
                    frames["expand_sustain_start"],
                    EXPANSION_SUSTAIN_STRENGTH,
                ),
                (
                    frames["expand_release_start"],
                    EXPANSION_SUSTAIN_STRENGTH,
                ),
                (frames["expand_release_end"], 0.0),
            ],
        )
        fields.append(field_object)

    obj["cloth_expansion_objects"] = ",".join(item.name for item in fields)
    obj["cloth_expansion_peak_strength"] = EXPANSION_STRENGTH
    obj["cloth_expansion_sustain_strength"] = EXPANSION_SUSTAIN_STRENGTH
    return fields, f"ready from {placement_source}"


def clear_legacy_rear_pull_fields(obj):
    """Disable rear Wind fields generated by the V7/V8 implementation."""

    names = {
        name
        for name in str(obj.get("cloth_rear_pull_objects", "")).split(",")
        if name
    }
    names.add(f"{LEGACY_REAR_PULL_OBJECT_PREFIX}{obj.name}")
    for candidate in bpy.data.objects:
        if candidate.name.startswith(LEGACY_REAR_PULL_OBJECT_PREFIX) and (
            candidate.name.endswith(f"_{obj.name}")
            or candidate.name == f"{LEGACY_REAR_PULL_OBJECT_PREFIX}{obj.name}"
        ):
            names.add(candidate.name)

    cleared = 0
    for name in names:
        if disable_generated_field(bpy.data.objects.get(name)):
            cleared += 1

    obj["cloth_rear_pull_objects"] = ""
    obj["cloth_rear_pull_object"] = ""
    return cleared


def source_group_vertex_weights(obj, group_name):
    """Return ``(vertex index, weight)`` pairs from one vertex group."""

    group = obj.vertex_groups.get(group_name)
    if group is None:
        return []

    result = []
    for vertex in obj.data.vertices:
        for item in vertex.groups:
            if item.group == group.index and item.weight > 0.001:
                result.append((vertex.index, item.weight))
                break
    return result


def replace_weight_group(obj, group_name, weighted_indices):
    """Replace one generated group without modifying semantic source groups."""

    old_group = obj.vertex_groups.get(group_name)
    if old_group is not None:
        obj.vertex_groups.remove(old_group)
    group = obj.vertex_groups.new(name=group_name)
    for vertex_index, weight in weighted_indices:
        group.add([vertex_index], min(1.0, max(0.0, weight)), "REPLACE")
    return group


def rebuild_rear_drag_pin_groups(obj, source_weights, roof_weights):
    """Build a roof base group plus a separately animated HEM contribution."""

    base_weights = {}
    for vertex_index, source_weight in roof_weights:
        base_weights[vertex_index] = min(
            1.0,
            source_weight * PIN_VERTEX_WEIGHT,
        )
    # Keep a tiny HEM membership so Cloth creates its pin constraints at frame
    # start. The animated mix adds the usable weight only during the drag.
    for vertex_index, source_weight in source_weights:
        base_weights[vertex_index] = max(
            base_weights.get(vertex_index, 0.0),
            min(1.0, source_weight * REAR_DRAG_RELEASE_VERTEX_WEIGHT),
        )
    pin_group = replace_weight_group(
        obj,
        REAR_DRAG_PIN_GROUP_NAME,
        base_weights.items(),
    )
    drag_group = replace_weight_group(
        obj,
        REAR_DRAG_WEIGHT_GROUP_NAME,
        (
            (vertex_index, source_weight * REAR_DRAG_VERTEX_WEIGHT)
            for vertex_index, source_weight in source_weights
        ),
    )
    return pin_group, drag_group


def get_or_create_rear_drag_weight_modifier(obj, cloth_modifier):
    """Create a VGroup mixer and place it immediately before Cloth."""

    modifier = obj.modifiers.get(REAR_DRAG_MIX_MODIFIER_NAME)
    if modifier is not None and modifier.type != "VERTEX_WEIGHT_MIX":
        modifier = None
    if modifier is None:
        modifier = obj.modifiers.new(
            name=REAR_DRAG_MIX_MODIFIER_NAME,
            type="VERTEX_WEIGHT_MIX",
        )

    modifier.vertex_group_a = REAR_DRAG_PIN_GROUP_NAME
    modifier.vertex_group_b = REAR_DRAG_WEIGHT_GROUP_NAME
    modifier.mix_mode = "ADD"
    modifier.mix_set = "OR"
    modifier.normalize = False
    modifier.show_viewport = True
    modifier.show_render = True

    mix_index = obj.modifiers.find(modifier.name)
    cloth_index = obj.modifiers.find(cloth_modifier.name)
    if mix_index > cloth_index:
        obj.modifiers.move(mix_index, cloth_index)
    return modifier


def get_or_rebuild_rear_drag_shape_key(obj, source_weights):
    """Create an idempotent outward-and-down target for the semantic hem."""

    if obj.data.shape_keys is None:
        obj.shape_key_add(name="Basis", from_mix=False)

    key_blocks = obj.data.shape_keys.key_blocks
    basis = key_blocks[0]
    target = key_blocks.get(REAR_DRAG_SHAPE_KEY_NAME)
    if target is None:
        target = obj.shape_key_add(name=REAR_DRAG_SHAPE_KEY_NAME, from_mix=False)

    for vertex_index in range(len(obj.data.vertices)):
        target.data[vertex_index].co = basis.data[vertex_index].co

    inverse_world = obj.matrix_world.inverted_safe()
    marker = bpy.data.objects.get(EXPANSION_CENTER_OBJECT_NAME)
    if marker is not None:
        horizontal_center = marker.matrix_world.translation.copy()
    else:
        minimum, maximum = cloth_world_bounds(obj)
        horizontal_center = minimum.copy()
        horizontal_center.x = (minimum.x + maximum.x) * 0.5
        horizontal_center.y = (minimum.y + maximum.y) * 0.5
    horizontal_center.z = 0.0

    for vertex_index, _source_weight in source_weights:
        world_point = obj.matrix_world @ basis.data[vertex_index].co
        outward = world_point.copy()
        outward.z = 0.0
        outward -= horizontal_center
        if outward.length_squared > 1.0e-12:
            outward.normalize()
        world_target = world_point + outward * (REAR_DRAG_OUTWARD_MM / 1000.0)
        world_target.z -= REAR_DRAG_DISTANCE_MM / 1000.0
        target.data[vertex_index].co = inverse_world @ world_target

    target.value = 0.0
    return target


def disable_rear_drag(obj, modifier):
    """Deactivate a previously generated drag while retaining reusable data."""

    obj["car_cover_rear_drag_schedule"] = False
    shape_keys = getattr(obj.data, "shape_keys", None)
    if shape_keys is not None:
        target_name = str(
            obj.get("car_cover_rear_drag_shape_key", REAR_DRAG_SHAPE_KEY_NAME)
        )
        target = shape_keys.key_blocks.get(target_name)
        if target is not None:
            target.driver_remove("value")
            target.value = 0.0

    modifier.settings.driver_remove("pin_stiffness")
    mix_modifier = obj.modifiers.get(REAR_DRAG_MIX_MODIFIER_NAME)
    if mix_modifier is not None and mix_modifier.type == "VERTEX_WEIGHT_MIX":
        mix_modifier.driver_remove("mask_constant")
        mix_modifier.mask_constant = 0.0
        mix_modifier.show_viewport = False
        mix_modifier.show_render = False
    generated_pin_name = str(
        obj.get("car_cover_rear_drag_pin_group", REAR_DRAG_PIN_GROUP_NAME)
    )
    if modifier.settings.vertex_group_mass == generated_pin_name:
        modifier.settings.vertex_group_mass = ""
        modifier.settings.pin_stiffness = 0.0


def configure_rear_drag(obj, modifier):
    """Pull HEM_REAR down and retain weak roof/hem guidance through frame 30."""

    old_field_count = clear_legacy_rear_pull_fields(obj)
    if not ENABLE_REAR_DRAG:
        disable_rear_drag(obj, modifier)
        return None, f"disabled; cleared {old_field_count} old fields"
    if not (
        0.0 < REAR_DRAG_DISTANCE_MM <= MAX_SAFE_REAR_DRAG_DISTANCE_MM
    ):
        raise RuntimeError(
            f"REAR_DRAG_DISTANCE_MM={REAR_DRAG_DISTANCE_MM} 超出安全范围；"
            f"90 帧预设请使用 1 到 {MAX_SAFE_REAR_DRAG_DISTANCE_MM:g} mm。"
        )
    if not (0.0 <= REAR_DRAG_OUTWARD_MM <= MAX_SAFE_REAR_DRAG_OUTWARD_MM):
        raise RuntimeError(
            f"REAR_DRAG_OUTWARD_MM={REAR_DRAG_OUTWARD_MM} 超出安全范围；"
            f"请使用 0 到 {MAX_SAFE_REAR_DRAG_OUTWARD_MM:g} mm。"
        )
    if not (0.0 < REAR_DRAG_VERTEX_WEIGHT <= 1.0):
        raise RuntimeError("REAR_DRAG_VERTEX_WEIGHT 必须在 0 到 1 之间。")
    if not (0.0 < REAR_DRAG_RELEASE_VERTEX_WEIGHT <= 0.02):
        raise RuntimeError(
            "REAR_DRAG_RELEASE_VERTEX_WEIGHT 必须大于 0 且不高于 0.02。"
        )
    if not (0.0 <= REAR_DRAG_SUSTAIN_FACTOR <= 1.0):
        raise RuntimeError("REAR_DRAG_SUSTAIN_FACTOR 必须在 0 到 1 之间。")
    if not (0.0 <= REAR_DRAG_SUSTAIN_PIN_FACTOR <= 1.0):
        raise RuntimeError("REAR_DRAG_SUSTAIN_PIN_FACTOR 必须在 0 到 1 之间。")
    if REAR_DRAG_PIN_STIFFNESS <= 0.0:
        raise RuntimeError("REAR_DRAG_PIN_STIFFNESS 必须大于 0。")

    source_weights = source_group_vertex_weights(obj, REAR_DRAG_GROUP_NAME)
    if not source_weights:
        disable_rear_drag(obj, modifier)
        return None, f"missing or empty {REAR_DRAG_GROUP_NAME}"

    roof_weights = (
        source_group_vertex_weights(obj, PIN_GROUP_NAME)
        if ENABLE_ROOF_PIN_DURING_SIMULATION
        else []
    )
    pin_group, drag_group = rebuild_rear_drag_pin_groups(
        obj,
        source_weights,
        roof_weights,
    )
    mix_modifier = get_or_create_rear_drag_weight_modifier(obj, modifier)
    target = get_or_rebuild_rear_drag_shape_key(obj, source_weights)
    frames = staged_frames()
    ramp_start = float(frames["drag_ramp_start"])
    ramp_end = float(frames["drag_ramp_end"])
    hold_end = float(frames["drag_hold_end"])
    release_end = float(frames["drag_release_end"])
    sustain_end = float(frames["drag_sustain_end"])
    # Ramp to the full HEM pin, then soften to a nonzero positional hold.
    # Keeping a weak hold prevents the hem from returning to its high Basis
    # position during simulations that continue beyond the 30-frame preset.
    drag_activity_expression = (
        f"max(0.0,min(1.0,(frame-{ramp_start:g})/"
        f"{ramp_end - ramp_start:g}))-"
        f"{1.0 - REAR_DRAG_SUSTAIN_PIN_FACTOR:g}*"
        f"max(0.0,min(1.0,(frame-{hold_end:g})/"
        f"{release_end - hold_end:g}))"
    )

    # Drivers are evaluated by Blender as animation input. Unlike writing
    # Cloth settings from frame_change_pre, they do not invalidate the point
    # cache when Bake reaches the first active drag frame.
    target.driver_remove("value")
    target_driver = target.driver_add("value").driver
    target_driver.type = "SCRIPTED"
    target_driver.expression = (
        f"max(0.0,min(1.0,(frame-{ramp_start:g})/"
        f"{ramp_end - ramp_start:g}))-"
        f"{1.0 - REAR_DRAG_SUSTAIN_FACTOR:g}*"
        f"max(0.0,min(1.0,(frame-{release_end:g})/"
        f"{sustain_end - release_end:g}))"
    )

    mix_modifier.driver_remove("mask_constant")
    mix_driver = mix_modifier.driver_add("mask_constant").driver
    mix_driver.type = "SCRIPTED"
    mix_driver.expression = drag_activity_expression

    modifier.settings.driver_remove("pin_stiffness")
    stiffness_driver = modifier.settings.driver_add("pin_stiffness").driver
    stiffness_driver.type = "SCRIPTED"
    stiffness_driver.expression = (
        f"{PIN_STIFFNESS:g}+"
        f"{REAR_DRAG_PIN_STIFFNESS - PIN_STIFFNESS:g}*"
        f"({drag_activity_expression})"
    )
    modifier.settings.vertex_group_mass = pin_group.name

    # Remove V9 handler schedule data if this .blend was already configured by
    # the pre-driver implementation that stopped Cloth Bake after three frames.
    obj["car_cover_rear_drag_schedule"] = False
    for property_name in (
        "car_cover_rear_drag_frames",
        "car_cover_rear_drag_factors",
        "car_cover_rear_drag_stiffnesses",
    ):
        if property_name in obj:
            del obj[property_name]
    obj["car_cover_rear_drag_shape_key"] = target.name
    obj["car_cover_rear_drag_pin_group"] = pin_group.name
    obj["car_cover_rear_drag_weight_group"] = drag_group.name
    obj["car_cover_rear_drag_mix_modifier"] = mix_modifier.name
    obj["car_cover_rear_drag_modifier"] = modifier.name
    obj["car_cover_rear_drag_driver"] = True

    obj["cloth_rear_drag_group"] = REAR_DRAG_GROUP_NAME
    obj["cloth_rear_drag_distance_mm"] = REAR_DRAG_DISTANCE_MM
    obj["cloth_rear_drag_outward_mm"] = REAR_DRAG_OUTWARD_MM
    obj["cloth_rear_drag_pin_stiffness"] = REAR_DRAG_PIN_STIFFNESS
    obj["cloth_rear_drag_vertex_count"] = len(source_weights)
    obj["cloth_roof_guide_vertex_count"] = len(roof_weights)

    # Replace any old in-memory handler with the driver-safe implementation.
    ensure_force_stage_handler()
    car_cover_force_stage_handler(bpy.context.scene)
    bpy.context.view_layer.update()
    old_field_note = (
        f", cleared {old_field_count} old winds" if old_field_count else ""
    )
    return target, (
        f"ready ({len(source_weights)} {REAR_DRAG_GROUP_NAME} vertices, "
        f"{len(roof_weights)} roof anchors, {REAR_DRAG_OUTWARD_MM:g} mm outward, "
        f"{REAR_DRAG_DISTANCE_MM:g} mm down peak, "
        f"{REAR_DRAG_DISTANCE_MM * REAR_DRAG_SUSTAIN_FACTOR:g} mm sustain, "
        f"{REAR_DRAG_SUSTAIN_PIN_FACTOR:.0%} pin hold"
        f"{old_field_note})"
    )


def apply_preset(obj):
    """Apply the embedded preset to one mesh object."""

    modifier = get_or_create_cloth_modifier(obj)
    settings = modifier.settings
    collision = modifier.collision_settings
    point_cache = getattr(modifier, "point_cache", None)
    was_baked = bool(getattr(point_cache, "is_baked", False))

    if point_cache is not None and not was_baked:
        point_cache.frame_start = bpy.context.scene.frame_start
        point_cache.frame_end = max(
            bpy.context.scene.frame_end,
            bpy.context.scene.frame_start + SIMULATION_END_OFFSET,
        )

    report_sewing_preflight(obj)

    # General simulation
    settings.quality = QUALITY_STEPS
    settings.time_scale = TIME_SCALE
    settings.mass = MASS_PER_VERTEX
    settings.air_damping = AIR_DAMPING

    # Blender's default Denim response: strong in-plane springs and moderate
    # bending resistance produce broad folds rather than a thin-sheet drape.
    settings.tension_stiffness = TENSION_STIFFNESS
    settings.compression_stiffness = COMPRESSION_STIFFNESS
    settings.shear_stiffness = SHEAR_STIFFNESS
    settings.bending_stiffness = BENDING_STIFFNESS
    settings.bending_model = BENDING_MODEL

    settings.tension_damping = TENSION_DAMPING
    settings.compression_damping = COMPRESSION_DAMPING
    settings.shear_damping = SHEAR_DAMPING
    settings.bending_damping = BENDING_DAMPING

    # The cover has an open hem, so closed-volume Cloth Pressure can leak and
    # propel the mesh. V7 keeps pressure disabled and uses bounded temporary
    # radial fields for open-cover expansion instead.
    if hasattr(settings, "use_pressure"):
        settings.use_pressure = False

    # Sewing
    settings.use_sewing_springs = ENABLE_SEWING
    # sewing_force_max is a force cap, not a breaking threshold. Ramping the
    # cap prevents an initial snap while the Sewing Springs remain connected.
    settings.sewing_force_max = MAX_SEWING_FORCE
    sewing_status = configure_sewing_force_driver(obj, modifier)
    obj["cloth_sewing_status"] = sewing_status
    obj["cloth_gravity_status"] = configure_gravity_driver(modifier)

    # Retain the roof anchor; rear-drag setup adds a weak sustained HEM hold.
    pin_group = obj.vertex_groups.get(PIN_GROUP_NAME)
    pin_indices = []
    if pin_group is not None:
        pin_indices = [
            vertex.index
            for vertex in obj.data.vertices
            if any(
                item.group == pin_group.index and item.weight > 0.001
                for item in vertex.groups
            )
        ]

    has_pin_reference = bool(pin_indices)

    if ENABLE_REAR_DRAG:
        # configure_rear_drag builds one combined weighted group so the single
        # Cloth Pin slot can guide both HEM_REAR and the weak roof anchor.
        settings.vertex_group_mass = ""
    elif not has_pin_reference or not ENABLE_ROOF_PIN_DURING_SIMULATION:
        settings.vertex_group_mass = ""
    else:
        # Normalize the small roof anchor so a stale weight of 1.0 cannot turn
        # it into a rigid support that falsifies the final cover shape.
        pin_group.add(pin_indices, PIN_VERTEX_WEIGHT, "REPLACE")
        settings.vertex_group_mass = PIN_GROUP_NAME
        settings.pin_stiffness = PIN_STIFFNESS

    # Cloth-to-vehicle collision
    collision.use_collision = ENABLE_OBJECT_COLLISION
    collision.collision_quality = COLLISION_QUALITY
    collision.distance_min = OBJECT_COLLISION_DISTANCE_MM / 1000.0
    collision.friction = OBJECT_COLLISION_FRICTION

    # Cloth-to-cloth collision
    collision.use_self_collision = ENABLE_SELF_COLLISION
    collision.self_distance_min = SELF_COLLISION_DISTANCE_MM / 1000.0
    collision.self_friction = SELF_COLLISION_FRICTION

    # Ensure the Cloth solver listens to Force fields when this Blender
    # version exposes per-field effector weights.
    effector_weights = getattr(settings, "effector_weights", None)
    if effector_weights is not None:
        effector_weights.force = 1.0
        if hasattr(effector_weights, "wind"):
            effector_weights.wind = 1.0

    # This changes only display normals, not simulation geometry or Fit data.
    if SHADE_SMOOTH:
        for polygon in obj.data.polygons:
            polygon.use_smooth = True

    if ENABLE_DISPLAY_SUBSURF:
        get_or_create_display_subsurf(obj)

    # Store enough metadata in the .blend file to identify the exact preset.
    obj["cloth_preset"] = PRESET_NAME
    obj["cloth_material_preset"] = MATERIAL_PRESET_NAME
    obj["cloth_preset_embedded"] = True
    obj["cloth_mesh_edge_target_mm"] = MESH_EDGE_TARGET_MM
    obj["cloth_mass"] = MASS_PER_VERTEX
    obj["cloth_tension"] = TENSION_STIFFNESS
    obj["cloth_compression"] = COMPRESSION_STIFFNESS
    obj["cloth_shear"] = SHEAR_STIFFNESS
    obj["cloth_bending"] = BENDING_STIFFNESS
    obj["cloth_sewing_force"] = MAX_SEWING_FORCE
    obj["cloth_shade_smooth"] = SHADE_SMOOTH
    obj["cloth_pin_vertex_weight"] = (
        PIN_VERTEX_WEIGHT if ENABLE_ROOF_PIN_DURING_SIMULATION else 0.0
    )

    top_down_object, top_down_status = configure_top_down_guide(obj)

    expansion_objects, expansion_status = configure_expansion_fields(
        obj,
        has_pin_reference,
    )

    rear_drag_target, rear_drag_status = configure_rear_drag(obj, modifier)

    return (
        was_baked,
        has_pin_reference,
        top_down_object,
        top_down_status,
        expansion_objects,
        expansion_status,
        rear_drag_target,
        rear_drag_status,
    )


def main():
    if bpy.context.mode != "OBJECT":
        raise RuntimeError("请先切换到 Object Mode，再运行脚本。")

    objects = [obj for obj in bpy.context.selected_objects if obj.type == "MESH"]
    if not objects:
        raise RuntimeError("请在 Object Mode 选择至少一个 Cloth Mesh 对象。")

    required_end = bpy.context.scene.frame_start + SIMULATION_END_OFFSET
    if bpy.context.scene.frame_end < required_end:
        bpy.context.scene.frame_end = required_end

    baked_objects = []

    print("")
    print("=" * 64)
    print(f"APPLY EMBEDDED PRESET: {PRESET_NAME}")
    print("=" * 64)

    for obj in objects:
        (
            was_baked,
            has_pin,
            top_down_object,
            top_down_status,
            expansion_objects,
            expansion_status,
            rear_drag_target,
            rear_drag_status,
        ) = apply_preset(obj)
        if was_baked:
            baked_objects.append(obj.name)

        print(
            f"{obj.name}: material={MATERIAL_PRESET_NAME}, "
            f"quality={QUALITY_STEPS}, mass={MASS_PER_VERTEX}, "
            f"bend={BENDING_STIFFNESS}, "
            f"sewing={SEWING_FORCE_START}->{MAX_SEWING_FORCE}, "
            f"self_collision={ENABLE_SELF_COLLISION}, pin={has_pin}, "
            f"top_down={top_down_status}, expansion={expansion_status}, "
            f"rear_drag={rear_drag_status}"
        )

        if top_down_object is None and ENABLE_TOP_DOWN_GUIDE:
            print(f"  [TOP Down skipped] {top_down_status}.")

        if not expansion_objects and ENABLE_STAGED_EXPANSION:
            print(
                f"  [Expansion skipped] {expansion_status}. "
                f"需要非空的 {PIN_GROUP_NAME}。"
            )

        if rear_drag_target is None and ENABLE_REAR_DRAG:
            print(
                f"  [Hem Drag skipped] {rear_drag_status}. "
                f"需要非空的语义组 {REAR_DRAG_GROUP_NAME}。"
            )

    print("=" * 64)
    print(f"完成：已应用到 {len(objects)} 个 Mesh 对象。")

    frames = staged_frames()
    print("")
    print("STAGED SIMULATION GUIDES:")
    if ENABLE_SEWING:
        print(
            f"  Sewing max force: {SEWING_FORCE_START:g} -> "
            f"{MAX_SEWING_FORCE:g} by {frames['sewing_ramp_end']}"
        )
        print(
            f"  Gravity: {SEWING_GRAVITY_FACTOR:g} through "
            f"{frames['gravity_ramp_start']} -> 1 at "
            f"{frames['gravity_ramp_end']}"
        )
    if ENABLE_TOP_DOWN_GUIDE:
        print(
            f"  TOP down Wind: {frames['start']} -> "
            f"{frames['top_down_ramp_end']} -> {frames['top_down_hold_end']} -> "
            f"OFF {frames['top_down_release_end']}"
        )
    if ENABLE_STAGED_EXPANSION:
        print(
            f"  Expand: {frames['expand_ramp_start']} -> "
            f"{frames['expand_ramp_end']} -> {frames['expand_hold_end']} -> "
            f"SUSTAIN {EXPANSION_SUSTAIN_STRENGTH:g} from "
            f"{frames['expand_sustain_start']} -> RELEASE "
            f"{frames['expand_release_start']} -> OFF "
            f"{frames['expand_release_end']}"
        )
    if ENABLE_REAR_DRAG:
        print(
            f"  HEM_REAR drag: {frames['drag_ramp_start']} -> "
            f"{frames['drag_ramp_end']} -> {frames['drag_hold_end']} -> "
            f"SOFT PIN {REAR_DRAG_SUSTAIN_PIN_FACTOR:.0%} at "
            f"{frames['drag_release_end']} -> "
            f"TARGET {REAR_DRAG_SUSTAIN_FACTOR:.0%} at "
            f"{frames['drag_sustain_end']}"
        )
    if bpy.context.scene.frame_end < frames["drag_sustain_end"]:
        print(
            f"  [Warning] Scene End={bpy.context.scene.frame_end}，"
            f"请至少设为 {frames['drag_sustain_end']}。"
        )

    if baked_objects:
        print("")
        print("[IMPORTANT] 以下对象存在已烘焙的 Cloth Cache：")
        for object_name in baked_objects:
            print(f"  - {object_name}")
        print("请执行 Physics > Cache > Delete Bake/Free Bake，回到第 1 帧重新模拟。")

    print("")
    print(
        "V13 前 25 帧优先缝合，第 90 帧关闭展开场并保留弱 HEM 引导。"
    )
    print(
        "显示细分仅用于观察；进行 Fit 数值分析时请关闭 CC Display Smooth。"
    )


if __name__ == "__main__":
    main()
