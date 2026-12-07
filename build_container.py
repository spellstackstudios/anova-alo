import numpy as np, trimesh
from trimesh.visual.material import PBRMaterial
from trimesh.visual import TextureVisuals

# Units: metres. Approx 6 qt (5.7 L) square container, ~24 cm wide, 20 cm tall.
H = 0.20          # height
B_BOT = 0.110     # half-width at base
B_TOP = 0.122     # half-width at rim (slight outward slope)
T = 0.003         # wall thickness (visual)
Z_BOT = 0.0

def ring(z, h):
    corners = np.array([[-h, -h], [h, -h], [h, h], [-h, h]])
    return [(x, y, z) for x, y in corners]

# Outer shell: bottom ring -> top ring, plus flat base; top left open (rim)
bot = ring(Z_BOT, B_BOT)
top = ring(H, B_TOP)
verts = np.array(bot + top + [(0, 0, Z_BOT)])
faces = []
for i in range(4):
    j = (i + 1) % 4
    faces.append([i, j, 4 + j]); faces.append([i, 4 + j, 4 + i])   # walls
# base fan
c = 8
for i in range(4):
    faces.append([c, (i + 1) % 4, i])
shell = trimesh.Trimesh(vertices=verts, faces=faces, process=True)
shell.fix_normals()

clear = PBRMaterial(name="clear_plastic",
                    baseColorFactor=[0.92, 0.96, 0.98, 0.25],
                    metallicFactor=0.0, roughnessFactor=0.08,
                    alphaMode="BLEND", doubleSided=True)
shell.visual = trimesh.visual.TextureVisuals(material=clear)

parts = [shell]

# Rim lip: thin torus-like box around top edge
for i in range(4):
    j = (i + 1) % 4
    a, b = np.array(top[i]), np.array(top[j])
    mid = (a + b) / 2
    length = np.linalg.norm(b - a)
    seg = trimesh.creation.box(extents=[length, 0.006, 0.006])
    ang = np.arctan2(b[1] - a[1], b[0] - a[0])
    R = trimesh.transformations.rotation_matrix(ang, [0, 0, 1])
    seg.apply_transform(R)
    seg.apply_translation([mid[0], mid[1], H])
    parts.append(seg)

# Handle on left (-X) side: small rounded grip
handle = trimesh.creation.capsule(radius=0.007, height=0.035)
handle.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2, [0,1,0]))
handle.apply_translation([-B_TOP - 0.010, 0, H * 0.72])
handle.visual = trimesh.visual.TextureVisuals(material=PBRMaterial(
    name="handle", baseColorFactor=[0.9, 0.95, 0.97, 0.6],
    alphaMode="BLEND", roughnessFactor=0.2, doubleSided=True))
parts.append(handle)

# Measurement markings on the inside of the front (-Y) wall
ink = PBRMaterial(name="marks", baseColorFactor=[0.02, 0.02, 0.02, 1.0],
                  roughnessFactor=0.6, doubleSided=True)
y_face = -B_BOT + 0.0045 + 0.0005   # just inside the front wall
# Tick positions (fraction of height): 8 qt top, 6L, 4L, 2L
ticks = {"8qt": 0.86, "6L": 0.70, "4L": 0.52, "2L": 0.32}
for name, f in ticks.items():
    z = H * f
    x0 = 0.02  # right-hand scale column
    main = trimesh.creation.box(extents=[0.035, 0.0015, 0.0035])
    main.apply_translation([x0 + 0.0175, y_face, z])
    main.visual = trimesh.visual.TextureVisuals(material=ink)
    parts.append(main)
    # minor tick (half-way between majors) in the same column
    if name != "2L":
        zm = z - H * 0.045
        minor = trimesh.creation.box(extents=[0.02, 0.0015, 0.0035])
        minor.apply_translation([x0 + 0.010, y_face, zm])
        minor.visual = trimesh.visual.TextureVisuals(material=ink)
        parts.append(minor)
    # vertical scale line
for x0 in [0.02]:
    line = trimesh.creation.box(extents=[0.0025, 0.0015, H * 0.80])
    line.apply_translation([x0 + 0.0, y_face, H * 0.45])
    line.visual = trimesh.visual.TextureVisuals(material=ink)
    parts.append(line)

scene = trimesh.Scene(parts)
scene.export("/mnt/user-data/outputs/rubbermaid_6qt_square_container.glb")
print("ok", [round(v,3) for v in scene.bounds.ravel()])
