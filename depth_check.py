import json
from statistics import median

import pyrealsense2 as rs


def estimate_depth(depth_mm, intrinsics, x, y):
    """Check a 5x5 patch around a detection in depth-image coordinates."""
    if not (2 <= x < intrinsics.width - 2 and 2 <= y < intrinsics.height - 2):
        return {"status": "patch_outside_image"}

    values = [
        depth_mm[row][col]
        for row in range(y - 2, y + 3)
        for col in range(x - 2, x + 3)
        if depth_mm[row][col] > 0
    ]
    result = {"valid_pixels": len(values)}
    if len(values) < 18:
        return {"status": "sparse_depth", **result}

    spread = max(values) - min(values)
    result["spread_mm"] = spread
    if spread > 50:
        return {"status": "mixed_depth", **result}

    point = rs.rs2_deproject_pixel_to_point(
        intrinsics, [float(x), float(y)], median(values) / 1000
    )
    return {"status": "usable_depth", **result, "camera_xyz_m": point}


def fixtures():
    intrinsics = rs.intrinsics()
    intrinsics.width, intrinsics.height = 9, 9
    intrinsics.ppx, intrinsics.ppy = 4.0, 4.0
    intrinsics.fx, intrinsics.fy = 100.0, 100.0
    intrinsics.model = rs.distortion.none

    flat = [[800] * 9 for _ in range(9)]
    sparse = [[800 if x % 2 else 0 for x in range(9)] for _ in range(9)]
    edge = [[800 if x < 6 else 1250 for x in range(9)] for _ in range(9)]
    return intrinsics, {"flat": flat, "holes": sparse, "depth_edge": edge}


if __name__ == "__main__":
    camera, frames = fixtures()
    print(json.dumps({
        name: estimate_depth(frame, camera, x=5, y=4)
        for name, frame in frames.items()
    }, indent=2))
