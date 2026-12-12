"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}
        self._inside = {}
        self._ground = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        key = id(box)
        if key in self._inside:
            return self._inside[key]
        pts, u, v = self.footprint(box)
        value = pts[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                    & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]
        self._inside[key] = value
        return value

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        key = id(box)
        if key in self._ground:
            return self._ground[key]
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            self._ground[key] = None
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            self._ground[key] = None
            return None
        self._ground[key] = ground
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules (P1 · Nhóm T12). ----

def _eligible_peer_values(peer_metrics, cls, value_key, n_key, min_n=10):
    """Return this class's metric from other lots with enough valid observations."""
    if not peer_metrics:
        return []
    return [row[value_key] for row in peer_metrics
            if row.get(n_key, 0) >= min_n and row.get(value_key) is not None]

def _yaw_diff_deg(a, b):
    d = abs(a - b) % math.tau
    return math.degrees(min(d, math.tau - d))


def batch_rule_base(lot, ctx, peer_metrics=None):
    """H1 · L-Z: |median dz| > 0.30 m and >= 0.20 m from same-class peer median."""
    evidence, flag = {}, False
    for cls in SIZES:
        diffs = []
        for b in lot:
            if b["label"] != cls:
                continue
            gz = ctx.ground_z(b)
            if gz is not None:
                diffs.append(base(b) - gz)
        if len(diffs) < 10:
            continue
        med = round(statistics.median(diffs), 3)
        peer_dz = _eligible_peer_values((peer_metrics or {}).get(cls, []), cls,
                                        "median_dz", "n_z", min_n=10)
        ref = statistics.median(peer_dz) if peer_dz else None
        delta = abs(med - ref) if ref is not None else None
        sign = 1 if med >= 0 else -1
        consistent = sum(1 for d in diffs if d * sign > 0.25) / len(diffs)
        evidence[f"median_dz_{cls.lower()}"] = med
        evidence[f"median_base_{cls.lower()}"] = round(
            statistics.median(base(b) for b in lot if b["label"] == cls), 3
        )
        evidence[f"n_gz_{cls.lower()}"] = len(diffs)
        evidence[f"consistent_z_{cls.lower()}"] = round(consistent, 3)
        evidence[f"peer_median_dz_{cls.lower()}"] = round(ref, 3) if ref is not None else None
        evidence[f"peer_delta_dz_{cls.lower()}"] = round(delta, 3) if delta is not None else None
        peer_count = len(peer_dz)
        evidence[f"n_peer_dz_{cls.lower()}"] = peer_count
        if abs(med) > 0.30 and delta is not None and delta >= 0.20 and peer_count >= 2 and consistent >= 0.70:
            flag = True
            evidence[f"flagged_{cls.lower()}"] = True
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx, peer_metrics=None):
    """H2 · L-SIZE: >35% outside Table 4.3 and >=20 pp above peer median, n >= 10."""
    evidence, flag = {}, False
    for cls, bounds in SIZES.items():
        grp = [b for b in lot if b["label"] == cls]
        if len(grp) < 10:
            continue
        out_43 = sum(
            any(not lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", bounds))
            for b in grp
        )
        out_share = round(out_43 / len(grp), 3)
        peer_shares = _eligible_peer_values((peer_metrics or {}).get(cls, []), cls,
                                            "out43_share", "n_size", min_n=10)
        ref = statistics.median(peer_shares) if peer_shares else None
        delta = out_share - ref if ref is not None else None
        evidence[f"n_{cls.lower()}"] = len(grp)
        evidence[f"out43_share_{cls.lower()}"] = out_share
        evidence[f"peer_median_out43_{cls.lower()}"] = round(ref, 3) if ref is not None else None
        evidence[f"peer_delta_out43_{cls.lower()}"] = round(delta, 3) if delta is not None else None
        evidence[f"n_peer_out43_{cls.lower()}"] = len(peer_shares)
        evidence[f"e3_share_{cls.lower()}"] = round(sum(1 for b in grp if rule_size(b, ctx)) / len(grp), 3)
        evidence[f"med_lwh_{cls.lower()}"] = [round(statistics.median(b[k] for b in grp), 2) for k in "lwh"]
        signatures = []
        for b in grp:
            signature = tuple(k + ("-" if b[k] < low else "+")
                              for k, (low, high) in zip("lwh", bounds)
                              if not low <= b[k] <= high)
            if signature:
                signatures.append(signature)
        if signatures:
            dominant_signature, dominant_count = statistics.mode(signatures), max(
                signatures.count(sig) for sig in set(signatures)
            )
            signature_share = dominant_count / len(signatures)
            evidence[f"dominant_size_signature_{cls.lower()}"] = list(dominant_signature)
            evidence[f"dominant_size_signature_share_{cls.lower()}"] = round(signature_share, 3)
        else:
            signature_share = 0.0
            evidence[f"dominant_size_signature_{cls.lower()}"] = []
            evidence[f"dominant_size_signature_share_{cls.lower()}"] = 0.0
        if (out_share > 0.35 and delta is not None and delta >= 0.20
                and len(peer_shares) >= 2 and signature_share >= 0.70):
            flag = True
            evidence[f"flagged_{cls.lower()}"] = True
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_xy(lot, ctx, peer_metrics=None):
    """H3 · L-XY: vector median >0.30 m and >=0.15 m above same-class peer median."""
    evidence, candidates = {}, []
    for cls in ("Car", "Cyclist", "Pedestrian"):
        dxs, dys = [], []
        for b in lot:
            if b["label"] != cls:
                continue
            pts = ctx.points_in(b)
            if len(pts) >= 5:
                dxs.append(float(np.median(pts[:, 0])) - b["x"])
                dys.append(float(np.median(pts[:, 1])) - b["y"])
        if len(dxs) < 10:
            continue
        mdx, mdy = statistics.median(dxs), statistics.median(dys)
        mag = round(math.hypot(mdx, mdy), 3)
        peer_mags = _eligible_peer_values((peer_metrics or {}).get(cls, []), cls,
                                          "med_xy_mag", "n_xy", min_n=10)
        ref = statistics.median(peer_mags) if peer_mags else None
        delta = mag - ref if ref is not None else None
        evidence[f"n_xy_{cls.lower()}"] = len(dxs)
        evidence[f"med_dx_{cls.lower()}"] = round(mdx, 3)
        evidence[f"med_dy_{cls.lower()}"] = round(mdy, 3)
        evidence[f"med_xy_mag_{cls.lower()}"] = mag
        evidence[f"peer_median_xy_{cls.lower()}"] = round(ref, 3) if ref is not None else None
        evidence[f"peer_delta_xy_{cls.lower()}"] = round(delta, 3) if delta is not None else None
        peer_count = len(peer_mags)
        evidence[f"n_peer_xy_{cls.lower()}"] = peer_count
        if mag > 0.30 and delta is not None and delta >= 0.15 and peer_count >= 2:
            candidates.append(cls)
            evidence[f"candidate_{cls.lower()}"] = True
    # Car LiDAR points are often biased toward the visible side of the body. Treat a Car-only
    # centroid shift as a review candidate; corroboration from another class is required to
    # call it a lot-wide XY offset.
    corroborating = [cls for cls in candidates if cls != "Car"]
    flag = bool(corroborating or len(candidates) >= 2)
    evidence["candidate_xy_classes"] = candidates
    evidence["flagged_xy_classes"] = candidates if flag else []
    if candidates == ["Car"]:
        evidence["review_note_xy"] = "Car-only centroid bias can come from LiDAR self-occlusion; inspect top/side view before an L-XY decision."
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx, peer_metrics=None):
    """H4 · L-YAW: >=60% nearest-Car pairs >135 deg and >=25 pp above peers (n >= 8).

    Also records the team's original same-side/parallel statistic as a secondary signal. It
    is evidence for manual review and does not replace the registered H4 decision criterion.
    """
    evidence = {}
    cycs = [b for b in lot if b["label"] == "Cyclist"]
    r8_diffs = []
    same_dir = opp_dir = 0
    for b in cycs:
        cars8 = [o for o in ctx.neighbors(b, 8.0) if o["label"] == "Car"]
        if cars8:
            near8 = min(cars8, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
            r8_diffs.append(_yaw_diff_deg(b["yaw"], near8["yaw"]))
        cars12 = [
            o for o in ctx.neighbors(b, 12.0)
            if o["label"] == "Car" and (o["y"] * b["y"] > 0) and abs(o["y"] - b["y"]) < 6.0
        ]
        par = [o for o in cars12 if _yaw_diff_deg(b["yaw"], o["yaw"]) < 30.0 or _yaw_diff_deg(b["yaw"], o["yaw"]) > 150.0]
        if par:
            near = min(par, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
            if _yaw_diff_deg(b["yaw"], near["yaw"]) < 30.0:
                same_dir += 1
            else:
                opp_dir += 1
    par_total = same_dir + opp_dir
    opp_share = round(opp_dir / par_total, 3) if par_total else 0.0
    opp135 = sum(1 for d in r8_diffs if d > 135.0)
    share135 = opp135 / len(r8_diffs) if r8_diffs else 0.0
    peer_shares = [row["gt135_share"] for row in (peer_metrics or [])
                   if row.get("n", 0) >= 8 and row.get("gt135_share") is not None]
    ref = statistics.median(peer_shares) if peer_shares else None
    delta = share135 - ref if ref is not None else None
    evidence["n_pairs_8m"] = len(r8_diffs)
    evidence["gt135_count_8m"] = opp135
    evidence["gt135_share_8m"] = round(share135, 3)
    evidence["peer_median_gt135_share"] = round(ref, 3) if ref is not None else None
    evidence["peer_delta_gt135_share"] = round(delta, 3) if delta is not None else None
    evidence["n_parallel_same_side"] = par_total
    evidence["opp_parallel_share"] = opp_share
    registered = len(r8_diffs) >= 8 and share135 >= 0.60 and delta is not None and delta >= 0.25
    supplemental = par_total >= 8 and opp_share >= 0.70
    evidence["registered_h4_flag"] = registered
    evidence["supplemental_parallel_flag"] = supplemental
    flag = registered or supplemental
    if supplemental and not registered:
        evidence["review_note"] = "Chỉ cờ theo chỉ số song song cùng phía bổ sung; H4 đăng ký chưa đạt. Cần xem camera trước khi kết luận."
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def reference_metrics(lot, ctx):
    """Measure H1–H4 inputs once so every lot can be compared with the other lots."""
    metrics = {cls: {} for cls in SIZES}
    for cls in SIZES:
        grp = [b for b in lot if b["label"] == cls]

        dz = [base(b) - ground for b in grp
              if (ground := ctx.ground_z(b)) is not None]
        if dz:
            metrics[cls].update(n_z=len(dz), median_dz=statistics.median(dz))

        if grp:
            bounds = SIZES[cls]
            out = sum(any(not low <= b[k] <= high
                          for k, (low, high) in zip("lwh", bounds)) for b in grp)
            metrics[cls].update(n_size=len(grp), out43_share=out / len(grp))

        offsets = []
        for b in grp:
            pts = ctx.points_in(b)
            if len(pts) >= 5:
                offsets.append((float(np.median(pts[:, 0])) - b["x"],
                                float(np.median(pts[:, 1])) - b["y"]))
        if offsets:
            dx = statistics.median(v[0] for v in offsets)
            dy = statistics.median(v[1] for v in offsets)
            metrics[cls].update(n_xy=len(offsets), med_xy_mag=math.hypot(dx, dy))

    diffs = []
    for cyc in (b for b in lot if b["label"] == "Cyclist"):
        cars = [b for b in ctx.neighbors(cyc, 8.0) if b["label"] == "Car"]
        if cars:
            car = min(cars, key=lambda b: math.hypot(b["x"] - cyc["x"], b["y"] - cyc["y"]))
            diffs.append(_yaw_diff_deg(cyc["yaw"], car["yaw"]))
    return {
        "classes": metrics,
        "yaw": {"n": len(diffs),
                "gt135_share": sum(d > 135.0 for d in diffs) / len(diffs) if diffs else None},
    }


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table, prepared, reference = [], [], [], {}, {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        prepared[name] = (boxes, ctx)
        reference[name] = reference_metrics(boxes, ctx)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))

    for name, (boxes, ctx) in prepared.items():
        class_peers = {cls: [reference[other]["classes"][cls]
                             for other in reference if other != name]
                       for cls in SIZES}
        yaw_peers = [reference[other]["yaw"] for other in reference if other != name]
        entries = []
        combined_evidence = {}
        for rule_name, rule in lot_rules:
            peers = yaw_peers if rule_name == "batch_rule_yaw" else class_peers
            result = rule(boxes, ctx, peers)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            combined_evidence.update(result.get("evidence", {}))
            if result.get("flag"):
                entries.append((result["type"], rule_name))
        if entries:
            # One auditable row per lot; retain every fired signal in evidence if several rules fire.
            report.append({"lot": name, "flag": True, "type": entries[0][0],
                           "evidence": {**combined_evidence,
                                        "triggered_types": [kind for kind, _ in entries],
                                        "triggered_rules": [rule_name for _, rule_name in entries]}})
        else:
            report.append({"lot": name, "flag": False, "type": "L-NONE",
                           "evidence": combined_evidence})
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
