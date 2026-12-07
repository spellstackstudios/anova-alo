import numpy as np, trimesh
from trimesh.visual.material import PBRMaterial
from trimesh.visual import TextureVisuals

# Units metres. Lid sized to the 6 qt container top (~24.4 cm square).
HALF = 0.122          # outer half-size of lid
PLATE = 0.0035        # plate thickness
SKIRT_H = 0.010       # rim lip depth
SKIRT_T = 0.0035      # rim lip thickness
KNUCKLE_R = 0.0045

clear = PBRMaterial(name="lid_clear", baseColorFactor=[0.93, 0.96, 0.98, 0.45],
                    roughnessFactor=0.25, alphaMode="BLEND", doubleSided=True)

def box(ext, c):
    b = trimesh.creation.box(extents=ext)
    b.apply_translation(c)
    return b

def panel(x0, x1, knuckle_ys, notch=False):
    """One half of the lid: plate + skirt on the three outer edges + hinge knuckles."""
    w = x1 - x0
    xc = (x0 + x1) / 2
    parts = []
    parts.append(box([w, 2*HALF, PLATE], [xc, 0, 0]))            # plate
    # skirt: outer edges only (seam side left open)
    parts.append(box([SKIRT_T, 2*HALF, SKIRT_H], [x0 if x0 < 0 else x1, 0, -SKIRT_H/2]) if False else None)
    outer_x = x0 if x0 < -1e-9 else x1
    if x0 < -1e-9:   # left half: outer edge is x0 (-X)
        parts.append(box([SKIRT_T, 2*HALF, SKIRT_H], [x0 + SKIRT_T/2, 0, -SKIRT_H/2]))
    else:            # right half: outer edge is x1 (+X)
        parts.append(box([SKIRT_T, 2*HALF, SKIRT_H], [x1 - SKIRT_T/2, 0, -SKIRT_H/2]))
    parts.append(box([w, SKIRT_T, SKIRT_H], [xc, -HALF + SKIRT_T/2, -SKIRT_H/2]))  # front edge
    parts.append(box([w, SKIRT_T, SKIRT_H], [xc,  HALF - SKIRT_T/2, -SKIRT_H/2]))  # back edge
    # corner grip tabs (small pads on the two outer corners)
    for y in (-HALF, HALF):
        parts.append(box([0.018, 0.018, PLATE], [outer_x + (-0.008 if outer_x < 0 else 0.008), y, 0]))
    # hinge knuckles along the seam (x=0)
    for y in knuckle_ys:
        k = trimesh.creation.cylinder(radius=KNUCKLE_R, height=0.030, sections=24)
        k.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2, [1,0,0]))
        k.apply_translation([0, y, 0])
        parts.append(k)
    m = trimesh.util.concatenate([p for p in parts if p is not None])
    return m

# Seam knuckles: left half takes the outer segments, right half the middle one
left = panel(-HALF, 0.0, knuckle_ys=[-0.085, 0.0, 0.085])
right = panel(0.0, HALF, knuckle_ys=[-0.0425, 0.0425])

# Full round hole in the back-right corner of the right panel
HOLE_R = 0.033   # sized to pass the Anova shaft (~5.9 cm wide)
hole = trimesh.creation.cylinder(radius=HOLE_R, height=0.02, sections=48)
hole.apply_translation([0.082, 0.082, 0])          # corner area, clear of the skirt
right = trimesh.boolean.difference([right, hole], engine="manifold")

# Hinge pin through the knuckles
pin = trimesh.creation.cylinder(radius=0.0018, height=2*HALF, sections=16)
pin.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2, [1,0,0]))

scene = trimesh.Scene()
left.visual = TextureVisuals(material=clear)
right.visual = TextureVisuals(material=clear)
pin.visual = TextureVisuals(material=PBRMaterial(name="pin", baseColorFactor=[0.2,0.2,0.2,1]))
scene.add_geometry(left, node_name="lid_left", geom_name="lid_left")
scene.add_geometry(right, node_name="lid_right", geom_name="lid_right")
scene.add_geometry(pin, node_name="hinge_pin", geom_name="hinge_pin")
scene.export("/mnt/user-data/outputs/rubbermaid_6qt_hinged_lid.glb")
print("bounds", np.round(scene.bounds, 3).tolist())
