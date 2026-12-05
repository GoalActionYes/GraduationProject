"""Replace the apron drainage strip with irregular, shallow side basins."""
from pathlib import Path

import numpy as np

from build import mesh
from court_paving import read_surface
from courtyard_apron_water import build_water


ROOT = Path(__file__).resolve().parent
MESH_ORIGIN_X = 20.055
ROLL_LANE_HALF_WIDTH = .75
BASINS = (
    # world X, world Y, longitudinal and lateral radius, angle, depth, rim shape
    (16.32, 1.59, .33, .43, -.22, .037, .1),
    (18.12, 1.64, .74, .71, .20, .053, 1.7),
    (18.39, 2.14, .44, .47, -.41, .036, 2.6),
    (19.65, 1.12, .25, .29, .39, .032, 5.0),
    (20.98, 1.67, .54, .44, -.34, .043, 4.1),
    (22.66, 1.16, .37, .43, .43, .032, 3.2),
    (23.48, 1.81, .22, .30, -.26, .024, .7),
)


def depressions(x, y):
    depth = np.zeros(np.broadcast_shapes(np.shape(x), np.shape(y)))
    for cx, cy, size_x, size_y, angle, amplitude, phase in BASINS:
        rx, ry = x - cx, y - cy
        c, s = np.cos(angle), np.sin(angle)
        u = (c*rx + s*ry) / size_x
        v = (-s*rx + c*ry) / size_y
        theta = np.arctan2(v, u)
        d = np.hypot(u, v) / (1 + .13*np.sin(3*theta+phase) + .065*np.sin(7*theta-phase))
        shoulder = np.clip((1.32-d)/.72, 0, 1)
        shoulder = shoulder*shoulder*(3-2*shoulder)
        depth = np.maximum(depth, amplitude*shoulder)
    stable_lane = np.clip((y-ROLL_LANE_HALF_WIDTH)/.21, 0, 1)
    return depth * stable_lane


def build_foundation(depth_at=depressions, name="CourtyardBasinFoundation", fine_start=15.6):
    # Match the original Path base extents. Use a fine grid only near the wells.
    xs = np.unique(np.round(np.r_[np.arange(-2.6, fine_start, .65), np.arange(fine_start, 24.6, .11),
                                  np.arange(24.6, 31., .65), 31.], 4))
    ys = np.unique(np.round(np.r_[np.arange(-5.4, .75, .64), np.arange(.75, 3.3, .088),
                                  np.arange(3.3, 5.4, .48), 5.4], 4))
    x, y = np.meshgrid(xs, ys, indexing="ij")
    h = -1.10 * depth_at(x, y)
    vertices = np.stack([x, h, y], axis=-1).reshape(-1, 3).tolist()
    uv = np.stack([x * .5, y * .5], axis=-1).reshape(-1, 2).tolist()
    width = len(ys)
    indices = []
    for i in range(len(xs) - 1):
        for j in range(width - 1):
            n = i * width + j
            indices.extend(((n, n + 1, n + width + 1), (n, n + width + 1, n + width)))
    # Close the perimeter down to the original foundation bottom.
    edge = ([i for i in range(width)]
            + [i * width + width - 1 for i in range(1, len(xs))]
            + [(len(xs)-1)*width+j for j in range(width-2, -1, -1)]
            + [i*width for i in range(len(xs)-2, 0, -1)])
    base = len(vertices)
    for index in edge:
        px, _, pz = vertices[index]
        vertices.append((px, -.54, pz))
        uv.append(uv[index])
    for i, n in enumerate(edge):
        j = (i + 1) % len(edge)
        indices.extend(((n, base+i, base+j), (n, base+j, edge[j])))
    mesh(name, vertices, indices, uv)


def main():
    positions, triangles, uv, color = read_surface(ROOT/"CourtGateApproach.glb")
    y, elevation, z = positions.T
    z *= 1.328
    world_x = MESH_ORIGIN_X-z
    d = depressions(world_x, y)
    assert np.all(d[y <= ROLL_LANE_HALF_WIDTH] == 0)
    elevation -= d
    color[:,1] = np.minimum(color[:,1], np.clip(1-d/.065, 0, 1))
    name = "CourtyardBasinCourse"
    mesh(name, positions, triangles, uv, color)
    build_water(ROOT/(name+".glb"), "CourtyardBasinPuddles",
                wet_region=lambda lateral, length: depressions(MESH_ORIGIN_X-length,lateral) > .004)
    build_foundation()


if __name__ == "__main__":
    main()
