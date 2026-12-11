"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def _corners(b):
    c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
    return [(b["x"] + c * u - s * v, b["y"] + s * u + c * v)
            for u, v in ((b["l"] / 2, b["w"] / 2), (-b["l"] / 2, b["w"] / 2),
                         (-b["l"] / 2, -b["w"] / 2), (b["l"] / 2, -b["w"] / 2))]


def _poly_area(poly):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _clip(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        inside = lambda p: (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], bx - ax, by - ay
                    t = ((ax - p[0]) * ey - (ay - p[1]) * ex) / (dx * ey - dy * ex)
                    out.append((p[0] + t * dx, p[1] + t * dy))
                out.append(q)
            elif inside(p):
                dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], bx - ax, by - ay
                t = ((ax - p[0]) * ey - (ay - p[1]) * ex) / (dx * ey - dy * ex)
                out.append((p[0] + t * dx, p[1] + t * dy))
        if not out:
            return []
    return out


def _bev_iou(a, b):
    if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > (a["l"] + b["l"]) / 2 + 1.0:
        return 0.0
    inter = _clip(_corners(a), _corners(b))
    inter_area = _poly_area(inter) if len(inter) >= 3 else 0.0
    return inter_area / max(1e-6, a["l"] * a["w"] + b["l"] * b["w"] - inter_area)


def _angle_diff(a, b):
    d = abs((a - b) % math.tau)
    return min(d, math.tau - d)


def _angle_mod_pi(a, b):
    d = abs((a - b) % math.pi)
    return min(d, math.pi - d)


def rule_day(box, ctx):
    """Flag E2 when bottom z deviates from nearby ground_z by > 0.30 m."""
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    """Flag E3 when any dimension falls outside class bounds +-15%."""
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    """Flag E6 when fewer than 5 LiDAR points fall inside the cuboid."""
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def rule_heading(box, ctx):
    """Flag E1 from full-body PCA misalignment (>30 deg) or opposite same-lane flow (>120 deg)."""
    if box["cls"] not in {"Car", "Truck", "Bus"} or math.hypot(box["x"], box["y"]) < 2.2:
        return []
    in_pts = ctx.points_in_box(box)
    if len(in_pts) >= 15 and box["l"] / box["w"] > 1.5:
        centered = in_pts[:, :2] - in_pts[:, :2].mean(axis=0)
        vals, vecs = np.linalg.eigh(np.cov(centered.T))
        idx = np.argsort(vals)[::-1]
        vals, vecs = vals[idx], vecs[:, idx]
        proj = centered @ vecs[:, 0]
        span = float(np.percentile(proj, 98) - np.percentile(proj, 2))
        if vals[0] / max(vals[1], 1e-6) > 3.5 and span > 2.2:
            ang = math.atan2(vecs[1, 0], vecs[0, 0])
            if _angle_mod_pi(box["yaw"], ang) > math.pi / 6:
                return ["E1"]
    if abs(box["x"]) < 10.0:
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        same_dir, opp_dir = 0, 0
        for other in ctx.boxes:
            if other["id"] == box["id"] or other["cls"] not in {"Car", "Truck", "Bus"}:
                continue
            if math.hypot(other["x"], other["y"]) < 2.2:
                continue
            dx, dy = other["x"] - box["x"], other["y"] - box["y"]
            du = abs(c * dx + s * dy)
            dv = abs(-s * dx + c * dy)
            if dv < 1.3 and du < 22.0:
                da = _angle_diff(box["yaw"], other["yaw"])
                if da < math.radians(35):
                    same_dir += 1
                elif da > math.radians(135):
                    opp_dir += 1
        if opp_dir >= 2 and same_dir == 0:
            return ["E1"]
    return []


def rule_center(box, ctx):
    """Flag E7 when nearby object points extend asymmetrically beyond the box center."""
    if math.hypot(box["x"], box["y"]) < 2.2:
        return []
    in_pts = ctx.points_in_box(box)
    if len(in_pts) < 5:
        return []
    ground = ctx.ground_z(box)
    z_min = (ground + 0.25) if ground is not None else (box["z"] - box["h"] / 2 + 0.2)
    z_max = box["z"] + box["h"] / 2 + 0.3
    u, v = ctx.footprint(box)
    near_obj = ctx.points[
        (u <= box["l"] / 2 + 0.6) & (v <= box["w"] / 2 + 0.4)
        & (ctx.points[:, 2] >= z_min) & (ctx.points[:, 2] <= z_max)
    ]
    if len(near_obj) < 20:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    dx = near_obj[:, 0] - box["x"]
    dy = near_obj[:, 1] - box["y"]
    su = c * dx + s * dy
    sv = -s * dx + c * dy
    u_lo, u_hi = float(np.percentile(su, 2)), float(np.percentile(su, 98))
    v_lo, v_hi = float(np.percentile(sv, 2)), float(np.percentile(sv, 98))
    u_mid = (u_lo + u_hi) / 2.0
    v_mid = (v_lo + v_hi) / 2.0
    out_u = max(-u_lo, u_hi) > box["l"] / 2 + 0.20
    out_v = max(-v_lo, v_hi) > box["w"] / 2 + 0.15
    if (abs(u_mid) > 0.55 and out_u) or (abs(v_mid) > 0.40 and out_v):
        return ["E7"]
    return []


def rule_overlap(box, ctx):
    """Flag E6 for ego-origin ghost boxes or overlapping duplicate boxes (BEV IoU > 0.08)."""
    if math.hypot(box["x"], box["y"]) < 2.2:
        return ["E6"]
    for other in ctx.neighbors(box, 3.5):
        if _bev_iou(box, other) > 0.08:
            return ["E6"]
    return []


def rule_occlusion(box, ctx):
    """Flag E8 when occluded flag conflicts with LiDAR point count or line-of-sight blocking."""
    n_pts = len(ctx.points_in_box(box))
    if box["occluded"] and n_pts > 60:
        return ["E8"]
    dist = math.hypot(box["x"], box["y"])
    if not box["occluded"] and dist > 4.0 and n_pts < 40:
        ang_self = math.atan2(box["y"], box["x"])
        half_ang = math.atan2(max(box["l"], box["w"]) / 2.0, dist)
        for other in ctx.boxes:
            if other["id"] == box["id"]:
                continue
            d_other = math.hypot(other["x"], other["y"])
            if 2.2 < d_other < dist - 1.5:
                ang_other = math.atan2(other["y"], other["x"])
                half_other = math.atan2(max(other["l"], other["w"]) / 2.0, d_other)
                if _angle_diff(ang_self, ang_other) < (half_other + half_ang * 0.4):
                    return ["E8"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
