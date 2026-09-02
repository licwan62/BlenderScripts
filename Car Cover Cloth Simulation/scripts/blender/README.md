# Blender Modules

| Module | Responsibility | Current status |
| --- | --- | --- |
| `project_config.py` | Load and validate project JSON | Blender-independent |
| `seam_naming.py` | Parse `S001_PANEL[_A\|_B]` names | Blender-independent |
| `repair_boundary.py` | Endpoint weld, small-gap bridge, boundary validation | Migrated existing implementation |
| `generate_cloth_mesh.py` | Uniform sampling and constrained Delaunay mesh | Migrated existing implementation |
| `generate_sewing.py` | Select seam paths and create Sewing Springs | Semantic ID pairing, A/B direction and legacy fallback integrated |
| `setup_cloth.py` | Apply Oxford cloth settings | Config-driven SmoothDrape V2 preset |
| `setup_cloth_standalone.py` | Apply the self-contained HemFit 50F V23 preset | Fast staged Sewing, temporary roof pin, delayed self-collision, localized HEM-down winds, seam-only post-Cloth Weld, and render-only display subdivision |
| `generate_collision_proxy.py` | Generate a smooth vehicle Collision Proxy | Reads `config/simulation.json`; delegates geometry work to the matching standalone implementation |
| `generate_collision_proxy_standalone.py` | Generate the same Collision Proxy without project dependencies | Embedded FastCollisionShell V5 settings; original evaluated topology, zero-or-one rear-wing support, optional voxel remesh, 18k-triangle collision budget, source-bounds correction, and Collision physics |
| `export_three_views.py` | Real-size three-view SVG/PNG export | Auxiliary reporting tool |

The default Collision Proxy preserves the evaluated source topology and overall
X/Y/Z bounds. Whole-vehicle voxel remeshing and smoothing are disabled. When
the merged source exceeds the 24,000-triangle hard budget, Collapse targets
18,000 triangles and a 3-degree planar dissolve removes redundant coplanar
facets. Candidate scoring can select either one rear wing or none. Only that
single component receives a downward support volume, closing the gap where a
falling cover could become pinched by a thin trailing edge.
Because that support deliberately changes local clearance below the wing, use
the original vehicle rather than the collision proxy for local Fit measurements.
If a deliberately tapered drape-support shell is needed, enable
`lower_body_inset` and save it as a separate proxy; do not use that altered
shell for Fit metrics.

## Standalone selection order

`generate_collision_proxy_standalone.py` leaves the generated proxy selected so
it can be inspected. Before running `setup_cloth_standalone.py`, select both the
actual car-cover mesh and the intended vehicle collision proxy. The cloth script
separates selected colliders from cloth candidates, prevents a collider from
receiving a Cloth modifier, and routes the simulation to an explicit
`CC_ACTIVE_COLLIDERS` collection. When no collider is selected, it falls back to
`CC_COLLISION_PROXY`; verify that collection is spatially aligned with the cloth.
If an older run already added Cloth to the proxy, remove that Cloth modifier.
Free the old Cloth bake, return to frame 1, rerun the script, and bake frames
1-50.

## Sewing and final seam closure

The V23 standalone cloth preset ramps the Sewing cap from 8 to 40 by frame 8,
then releases it to a sustained value of 6 by frame 18. Bending stiffness
recovers from 18 to the final denim value 25 over the same fitting stage. The
simulation then continues through frame 50. Localized downward winds remain
off through frame 18, ramp around every available `HEM_FRONT` / `HEM_REAR`
group, peak during frames 36-41, and settle to a weak sustain by frame 47.
Missing HEM groups are reported but do not prevent the available groups from
running. These winds do not create an XYZ HEM Pin or replace the temporary
roof-pin release.

Blender Sewing Springs pull loose-edge endpoints together but do not merge the
base-mesh vertices. `CC Post-Cloth Seam Weld` therefore runs after Cloth and is
limited to the sewing endpoints. With the normal scene start of frame 1, its
threshold remains zero through frame 18 and becomes 6 mm at frame 19, after the
sewing-force release. It changes only the evaluated/final mesh and never feeds
changed topology back into the Cloth solver.

`CC Display Smooth` remains enabled for rendering but is disabled in the
viewport by default. A live Catmull-Clark modifier after the changing Weld
topology otherwise rebuilds its subdivision topology every frame and makes
Blender appear stuck at frame 18 while frame 19 is evaluated. Enable it in the
viewport only when previewing a settled frame. To make the seam closure
permanent, first bake or duplicate the settled frame, then apply Cloth and Weld
on the duplicate.

Both `generate_sewing.py` and the V23 setup preflight reject a vertex connected
to more than two loose sewing edges. Such a many-to-one hub is a topology error
that creates the tail "black-hole" effect; increasing Sewing force would make
it worse rather than correct it.

Planned modules from `doc/AGENT.md` that do not yet have production implementations are intentionally not represented by empty Python files. Add them with tests as the pipeline grows: `import_pattern`, `validate_pattern`, `parse_seams`, `arrange_panels`, `setup_pin`, `run_simulation`, `analyze_fit`, and `export_report`.

## Standalone policy

Every executable Blender workflow added from this point forward must ship a
matching `*_standalone.py` entry point. A standalone entry point may import
Blender/Python standard modules, but must not read project JSON or import local
project modules, so it can be pasted into a `.blend` Text block. Pure helper
modules such as `project_config.py` and `seam_naming.py` are not executable
workflow entry points and do not need standalone duplicates.
