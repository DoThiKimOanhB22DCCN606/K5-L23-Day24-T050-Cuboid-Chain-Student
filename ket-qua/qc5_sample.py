
import argparse
import csv
import hashlib
import math
import random
from pathlib import Path

FIELDS = "qc_id,lat,frame,box_id,class,dist_m,dung_sai,ma_loi,muc,rule_id,ambiguous_pending,ghi_chu".split(",")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--quota", type=int, default=12)
    ap.add_argument("--snapshot", action="append", required=True, help="L<n>=path to r2_L<n>_K2.csv")
    ap.add_argument("--assess", type=Path, help="CSV of already-checked rows")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    assess = {}
    if a.assess:
        with a.assess.open(newline="", encoding="utf-8-sig") as h:
            assess = {(r["lat"], r["frame"], r["box_id"]): r for r in csv.DictReader(h)}
    rng = random.Random(a.seed)
    rows, digest = [], hashlib.sha256()
    for spec in sorted(a.snapshot):
        part, path = spec.split("=", 1)
        data = Path(path).read_bytes()
        digest.update(part.encode() + data)
        with Path(path).open(newline="", encoding="utf-8-sig") as h:
            boxes = [r for r in csv.DictReader(h) if math.hypot(float(r["x"]), float(r["y"])) <= 50]
        near = [b for b in boxes if math.hypot(float(b["x"]), float(b["y"])) <= 30]
        far = [b for b in boxes if b not in near]
        n_far = min(len(far), max(a.quota // 3, 1)) if far else 0
        pick = rng.sample(far, n_far) + rng.sample(near, min(len(near), a.quota - n_far))
        heavy = [b for b in boxes if b["class"] in {"Truck", "Bus"} and b not in pick]
        if heavy and not any(b["class"] in {"Truck", "Bus"} for b in pick):
            pick.append(rng.choice(heavy))
        for b in sorted(pick, key=lambda b: (b["frame"], b["id"])):
            dist = math.hypot(float(b["x"]), float(b["y"]))
            row = dict(lat=part, frame=b["frame"], box_id=b["id"], **{"class": b["class"]}, dist_m=f"{dist:.2f}",
                       dung_sai="cho_kiem", ma_loi="", muc="", rule_id="R_QC5_PENDING", ambiguous_pending="1",
                       ghi_chu="Chưa kiểm")
            got = assess.get((part, b["frame"], b["id"]))
            if got:
                row.update({k: got[k] for k in ("dung_sai", "ma_loi", "muc", "rule_id", "ambiguous_pending", "ghi_chu")})
            rows.append(row)
    for i, r in enumerate(rows, 1):
        r["qc_id"] = f"QC-{i:03d}"
    with a.out.open("w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} cuboid, seed {a.seed}, SHA256 bộ snapshot {digest.hexdigest()[:16]} -> {a.out}")


if __name__ == "__main__":
    main()
