from __future__ import annotations

import json
import ast
from pathlib import Path
import sys
import unittest


PROJECT_ROOT = Path(__file__).resolve().parents[2]
BLENDER_SCRIPTS = PROJECT_ROOT / "scripts" / "blender"
sys.path.insert(0, str(BLENDER_SCRIPTS))

from project_config import (  # noqa: E402
    load_cloth_preset,
    load_fit_thresholds,
    load_simulation_config,
)


class ProjectConfigTests(unittest.TestCase):
    def test_all_json_files_are_valid_objects(self) -> None:
        for path in (PROJECT_ROOT / "config").rglob("*.json"):
            with self.subTest(path=path):
                value = json.loads(path.read_text(encoding="utf-8"))
                self.assertIsInstance(value, dict)
                self.assertEqual(value["schema_version"], 1)

    def test_standard_mesh_edge_is_50_mm(self) -> None:
        cloth = load_cloth_preset()
        simulation = load_simulation_config()
        self.assertEqual(cloth["mesh_edge_target_mm"], 50.0)
        self.assertEqual(simulation["cloth_mesh"]["target_edge_mm"], 50.0)

    def test_sewing_force_is_bounded(self) -> None:
        cloth = load_cloth_preset()
        force = cloth["sewing"]["max_force"]
        self.assertGreater(force, 0.0)
        self.assertLessEqual(force, 15.0)

    def test_smooth_drape_profile_limits_fine_wrinkle_bias(self) -> None:
        cloth = load_cloth_preset()
        self.assertEqual(cloth["preset"], "Oxford_210D_SmoothDrape_V2")
        self.assertLessEqual(cloth["stiffness"]["compression"], 30.0)
        self.assertLessEqual(cloth["stiffness"]["shear"], 30.0)
        self.assertGreaterEqual(cloth["stiffness"]["bending"], 8.0)
        self.assertGreaterEqual(cloth["damping"]["bending"], 5.0)
        self.assertTrue(cloth["display"]["shade_smooth"])

    def test_standalone_denim_preset_is_self_contained(self) -> None:
        cloth = load_cloth_preset()
        path = PROJECT_ROOT / "scripts" / "blender" / "setup_cloth_standalone.py"
        source = path.read_text(encoding="utf-8")
        tree = ast.parse(source)

        imported_modules = {
            alias.name
            for node in tree.body
            if isinstance(node, ast.Import)
            for alias in node.names
        }
        self.assertEqual(imported_modules, {"bpy"})
        self.assertNotIn("project_config", source)
        self.assertNotIn(".keyframe_insert(", source)
        self.assertIn("bpy.app.handlers.frame_change_pre", source)
        self.assertIn('target.driver_add("value")', source)
        self.assertIn('driver_add("pin_stiffness")', source)
        self.assertNotIn('obj["car_cover_rear_drag_schedule"] = True', source)

        constants = {}
        for node in tree.body:
            if not isinstance(node, ast.Assign) or len(node.targets) != 1:
                continue
            target = node.targets[0]
            if isinstance(target, ast.Name):
                try:
                    constants[target.id] = ast.literal_eval(node.value)
                except (ValueError, TypeError):
                    pass

        self.assertEqual(constants["PRESET_NAME"], "Blender_Denim_SewExpand_90F_V13")
        self.assertEqual(constants["MATERIAL_PRESET_NAME"], "Blender Default Denim")
        self.assertEqual(constants["SIMULATION_END_OFFSET"], 89)
        self.assertEqual(constants["QUALITY_STEPS"], 12)
        self.assertEqual(constants["MASS_PER_VERTEX"], 1.0)
        self.assertLessEqual(constants["TIME_SCALE"], 2.0)
        self.assertEqual(constants["BENDING_STIFFNESS"], 10.0)
        self.assertGreater(constants["MAX_SEWING_FORCE"], cloth["sewing"]["max_force"])
        self.assertLessEqual(constants["MAX_SEWING_FORCE"], 30.0)
        self.assertGreater(constants["SEWING_FORCE_START"], 0.0)
        self.assertLess(constants["SEWING_FORCE_START"], constants["MAX_SEWING_FORCE"])
        self.assertLess(
            constants["SELF_COLLISION_DISTANCE_MM"],
            cloth["self_collision"]["distance_mm"],
        )
        self.assertIsInstance(constants["ENABLE_REAR_DRAG"], bool)
        self.assertEqual(constants["REAR_DRAG_GROUP_NAME"], "HEM_REAR")
        self.assertEqual(constants["REAR_DRAG_PIN_GROUP_NAME"], "CC_REAR_DRAG_PIN")
        self.assertGreater(constants["REAR_DRAG_DISTANCE_MM"], 0.0)
        self.assertLessEqual(
            constants["REAR_DRAG_DISTANCE_MM"],
            constants["MAX_SAFE_REAR_DRAG_DISTANCE_MM"],
        )
        self.assertGreater(constants["REAR_DRAG_OUTWARD_MM"], 0.0)
        self.assertLessEqual(
            constants["REAR_DRAG_OUTWARD_MM"],
            constants["MAX_SAFE_REAR_DRAG_OUTWARD_MM"],
        )
        self.assertGreater(constants["REAR_DRAG_PIN_STIFFNESS"], 0.0)
        self.assertGreater(constants["REAR_DRAG_VERTEX_WEIGHT"], 0.0)
        self.assertLessEqual(constants["REAR_DRAG_VERTEX_WEIGHT"], 1.0)
        self.assertEqual(constants["REAR_DRAG_SUSTAIN_FACTOR"], 1.0)
        self.assertGreater(constants["REAR_DRAG_SUSTAIN_PIN_FACTOR"], 0.0)
        self.assertGreater(constants["REAR_DRAG_RELEASE_VERTEX_WEIGHT"], 0.0)
        self.assertLessEqual(constants["REAR_DRAG_RELEASE_VERTEX_WEIGHT"], 0.02)
        self.assertGreater(constants["EXPANSION_STRENGTH"], 0.0)
        self.assertGreater(constants["EXPANSION_SUSTAIN_STRENGTH"], 0.0)
        self.assertLess(
            constants["EXPANSION_SUSTAIN_STRENGTH"],
            constants["EXPANSION_STRENGTH"],
        )
        self.assertTrue(constants["REQUIRE_PIN_FOR_EXPANSION"])
        self.assertTrue(constants["ENABLE_STAGED_EXPANSION"])
        self.assertEqual(constants["EXPANSION_FIELD_COUNT"], 5)
        self.assertGreaterEqual(constants["EXPANSION_AXIS_SPREAD"], 0.4)
        self.assertGreaterEqual(constants["EXPANSION_MAX_DISTANCE_MM"], 1500.0)
        self.assertTrue(constants["ENABLE_ROOF_PIN_DURING_SIMULATION"])
        self.assertFalse(constants["ENABLE_TOP_DOWN_GUIDE"])
        self.assertEqual(constants["TOP_PANEL_GROUP_NAMES"], ("PANEL_TOP", "TOP"))
        self.assertEqual(constants["TENSION_STIFFNESS"], 40.0)
        self.assertEqual(constants["COMPRESSION_STIFFNESS"], 40.0)
        self.assertEqual(constants["SHEAR_STIFFNESS"], 40.0)
        self.assertEqual(constants["TENSION_DAMPING"], 25.0)
        self.assertGreaterEqual(
            constants["EXPANSION_RAMP_START"],
            constants["SEWING_RAMP_END"],
        )
        self.assertLess(
            constants["GRAVITY_RAMP_START"],
            constants["GRAVITY_RAMP_END"],
        )
        self.assertGreater(
            constants["REAR_DRAG_RELEASE_END"],
            constants["EXPANSION_HOLD_END"],
        )
        self.assertLessEqual(constants["REAR_DRAG_RELEASE_END"], 89)
        self.assertGreater(
            constants["REAR_DRAG_SUSTAIN_END"],
            constants["REAR_DRAG_RELEASE_END"],
        )
        self.assertLessEqual(constants["REAR_DRAG_SUSTAIN_END"], 89)

    def test_fit_thresholds_remain_marked_for_calibration(self) -> None:
        thresholds = load_fit_thresholds()
        self.assertTrue(thresholds["calibration_required"])
        self.assertEqual(
            thresholds["thresholds"]["max_stretch"]["pass_max_ratio"],
            0.03,
        )


if __name__ == "__main__":
    unittest.main()
