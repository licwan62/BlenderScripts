# Blender Modules

| Module | Responsibility | Current status |
| --- | --- | --- |
| `project_config.py` | Load and validate project JSON | Blender-independent |
| `seam_naming.py` | Parse `S001_PANEL[_A\|_B]` names | Blender-independent |
| `repair_boundary.py` | Endpoint weld, small-gap bridge, boundary validation | Migrated existing implementation |
| `generate_cloth_mesh.py` | Uniform sampling and constrained Delaunay mesh | Migrated existing implementation |
| `generate_sewing.py` | Select seam paths and create Sewing Springs | Semantic ID pairing, A/B direction and legacy fallback integrated |
| `setup_cloth.py` | Apply Oxford cloth settings | Config-driven SmoothDrape V2 preset |
| `setup_cloth_standalone.py` | Apply the self-contained StagedSewWeld 120F V21 preset | Stronger staged Sewing, temporary low bending resistance, seam-only post-Cloth Weld, legacy-field cleanup, and dedicated proxy-collection routing |
| `generate_collision_proxy.py` | Generate a smooth vehicle Collision Proxy | Reads `config/simulation.json`; delegates geometry work to the matching standalone implementation |
| `generate_collision_proxy_standalone.py` | Generate the same Collision Proxy without project dependencies | Embedded TopologyDecimatedShell V4 settings; original evaluated topology, zero-or-one rear-wing support, optional voxel remesh, decimation, source-bounds correction, and Collision physics |
| `export_three_views.py` | Real-size three-view SVG/PNG export | Auxiliary reporting tool |

The default Collision Proxy preserves the evaluated source topology and overall
X/Y/Z bounds. Whole-vehicle voxel remeshing and smoothing are disabled; the
merged evaluated meshes are decimated only when they exceed the configured face
range. Candidate scoring can select either one rear wing or none. Only that
single component receives a downward support volume, closing the gap where a
falling cover could become pinched by a thin trailing edge.
Because that support deliberately changes local clearance below the wing, use
the original vehicle rather than the collision proxy for local Fit measurements.
If a deliberately tapered drape-support shell is needed, enable
`lower_body_inset` and save it as a separate proxy; do not use that altered
shell for Fit metrics.

## Standalone selection order

`generate_collision_proxy_standalone.py` leaves the generated proxy selected so
it can be inspected. Before running `setup_cloth_standalone.py`, deselect that
proxy and select only the actual car-cover mesh. The cloth script rejects every
mesh tagged as a generated proxy, placed in `CC_COLLISION_PROXY`, or carrying a
Collision modifier, so a collider cannot accidentally receive a Cloth modifier.
If an older run already added Cloth to the proxy, remove that Cloth modifier,
select the car-cover mesh, return to frame 1, clear its Cloth cache, and rerun
the cloth script.

## Sewing and final seam closure

The V21 standalone cloth preset raises the staged Sewing cap from 20 to 30.
Curved panels use bending stiffness 6 during the active sewing stage; it then
recovers to the final denim value 18 between frames 30 and 60. This lets a
curved boundary rotate into alignment without making the entire final cover
permanently soft.

Blender Sewing Springs pull loose-edge endpoints together but do not merge the
base-mesh vertices. `CC Post-Cloth Seam Weld` therefore runs after Cloth and is
limited to the sewing endpoints. Its threshold remains zero through frame 49
and becomes 6 mm at frame 50, after the sewing-force release. It changes only
the evaluated/final mesh and never feeds changed topology back into the Cloth
solver. To make that closure permanent, first bake or duplicate the settled
frame, then apply Cloth and Weld on the duplicate.

Both `generate_sewing.py` and the V21 setup preflight reject a vertex connected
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
