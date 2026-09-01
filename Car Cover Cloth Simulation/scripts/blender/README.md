# Blender Modules

| Module | Responsibility | Current status |
| --- | --- | --- |
| `project_config.py` | Load and validate project JSON | Blender-independent |
| `seam_naming.py` | Parse `S001_PANEL[_A\|_B]` names | Blender-independent |
| `repair_boundary.py` | Endpoint weld, small-gap bridge, boundary validation | Migrated existing implementation |
| `generate_cloth_mesh.py` | Uniform sampling and constrained Delaunay mesh | Migrated existing implementation |
| `generate_sewing.py` | Select seam paths and create Sewing Springs | Semantic ID pairing, A/B direction and legacy fallback integrated |
| `setup_cloth.py` | Apply Oxford cloth settings | Config-driven SmoothDrape V2 preset |
| `setup_cloth_standalone.py` | Apply CollisionSafe 30F V11 with embedded constants | Lightweight cloth, ramped sewing, five-field coverage, and HEM weights released to a roof-only final guide |
| `export_three_views.py` | Real-size three-view SVG/PNG export | Auxiliary reporting tool |

Planned modules from `doc/AGENT.md` that do not yet have production implementations are intentionally not represented by empty Python files. Add them with tests as the pipeline grows: `import_pattern`, `validate_pattern`, `parse_seams`, `arrange_panels`, `generate_collision_proxy`, `setup_pin`, `run_simulation`, `analyze_fit`, and `export_report`.
