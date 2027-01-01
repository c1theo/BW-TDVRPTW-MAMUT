#!/usr/bin/env python3
"""
Zero-Shared-Code Independent Exact-Rational TDVRPTW Checker for MAMUT-routing Lera2026.

Verifies a .sol file against a MAMUT-routing Lera2026 .vrp.json + .igp.json.gz sidecar
using pure-Python exact rational arithmetic (fractions.Fraction on binary64-exact inputs),
independently verifying:
  1. Customer visit partition (every customer 1..n visited exactly once, zero invalid IDs).
  2. Fleet size limit (number of non-empty routes <= num_vehicles).
  3. Vehicle capacity limit (sum of route demands <= vehicle_capacity).
  4. Exact IGP 5-period FIFO time-dependent arrival, hard time windows [ready_i, due_i],
     arc departure <= horizon[1], and depot return <= due_0.
  5. Exact minimum-duration optimal depot departure via exact rational PWL composition.
"""

from __future__ import annotations

import gzip
import json
import math
import os
import sys
from fractions import Fraction
from typing import Dict, List, Tuple

sys.set_int_max_str_digits(0)


def _frac(x: float) -> Fraction:
    return Fraction(float(x))


def load_instance(vrp_json_path: str, repo_root: str) -> Dict:
    with open(vrp_json_path, "r", encoding="utf-8") as f:
        inst = json.load(f)
    cat_path = os.path.join(repo_root, inst["td"]["categories_path"])
    with gzip.open(cat_path, "rt", encoding="utf-8") as f:
        cats = json.load(f)["categories"]
    inst["_cats"] = cats
    return inst


def parse_sol_file(sol_path: str) -> Tuple[List[List[int]], float | None]:
    routes: List[List[int]] = []
    reported_cost: float | None = None
    with open(sol_path, "r", encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            if not line:
                continue
            if line.startswith("Route #"):
                rhs = line.split(":", 1)[1].strip()
                if rhs:
                    routes.append([int(tok) for tok in rhs.split()])
            elif line.startswith("Cost"):
                parts = line.split()
                if len(parts) >= 2:
                    reported_cost = float(parts[1])
    return routes, reported_cost


def igp_arrival_exact(
    dist: Fraction,
    speeds: List[Fraction],
    p_bounds: List[Fraction],
    t: Fraction,
) -> Fraction:
    if dist == 0:
        return t
    cur_t = t
    rem = dist
    k = 0
    while k < 4 and cur_t >= p_bounds[k + 1]:
        k += 1
    while True:
        v = speeds[k]
        if k == 4:
            return cur_t + rem / v
        t_end = p_bounds[k + 1]
        max_d = (t_end - cur_t) * v
        if rem <= max_d:
            return cur_t + rem / v
        rem -= max_d
        cur_t = t_end
        k += 1


def igp_departure_exact(
    dist: Fraction,
    speeds: List[Fraction],
    p_bounds: List[Fraction],
    arr: Fraction,
) -> Fraction:
    if dist == 0:
        return arr
    cur_t = arr
    rem = dist
    k = 4
    while k > 0 and cur_t <= p_bounds[k]:
        k -= 1
    while True:
        v = speeds[k]
        if k == 0:
            return cur_t - rem / v
        t_start = p_bounds[k]
        max_d = (cur_t - t_start) * v
        if rem <= max_d:
            return cur_t - rem / v
        rem -= max_d
        cur_t = t_start
        k -= 1


def clip_y_upper(pts: List[Tuple[Fraction, Fraction]], y_cap: Fraction) -> List[Tuple[Fraction, Fraction]]:
    out: List[Tuple[Fraction, Fraction]] = []
    for idx, (x, y) in enumerate(pts):
        if y <= y_cap:
            out.append((x, y))
        else:
            if idx > 0 and pts[idx - 1][1] < y_cap:
                x0, y0 = pts[idx - 1]
                x_cut = x0 + (y_cap - y0) * (x - x0) / (y - y0)
                out.append((x_cut, y_cap))
            break
    return out


def prune_collinear(pts: List[Tuple[Fraction, Fraction]]) -> List[Tuple[Fraction, Fraction]]:
    if len(pts) <= 2:
        return pts
    out = [pts[0]]
    for i in range(1, len(pts) - 1):
        x0, y0 = out[-1]
        x1, y1 = pts[i]
        x2, y2 = pts[i + 1]
        if (y1 - y0) * (x2 - x1) != (y2 - y1) * (x1 - x0):
            out.append((x1, y1))
    out.append(pts[-1])
    return out


def compose_leg_exact(
    f_pts: List[Tuple[Fraction, Fraction]],
    dist: Fraction,
    speeds: List[Fraction],
    p_bounds: List[Fraction],
    H: Fraction,
    e_v: Fraction,
    l_v: Fraction,
    s_v: Fraction,
    is_depot_return: bool,
) -> List[Tuple[Fraction, Fraction]]:
    f_pts = clip_y_upper(f_pts, H)
    if not f_pts:
        return []

    y_min = f_pts[0][1]
    y_max = f_pts[-1][1]
    ak: List[Fraction] = []
    for m in range(1, 5):
        pb = p_bounds[m]
        if y_min < pb < y_max:
            ak.append(pb)
        t_pre = igp_departure_exact(dist, speeds, p_bounds, pb)
        if y_min < t_pre < y_max:
            ak.append(t_pre)
    ak.sort()

    g_pts: List[Tuple[Fraction, Fraction]] = []
    ki = 0
    for i, (x0, y0) in enumerate(f_pts):
        if not g_pts or x0 > g_pts[-1][0]:
            g_pts.append((x0, igp_arrival_exact(dist, speeds, p_bounds, y0)))
        if i + 1 < len(f_pts):
            x1, y1 = f_pts[i + 1]
            if y1 > y0:
                while ki < len(ak) and ak[ki] <= y0:
                    ki += 1
                while ki < len(ak) and ak[ki] < y1:
                    ax = ak[ki]
                    ki += 1
                    xd = x0 + (ax - y0) * (x1 - x0) / (y1 - y0)
                    if xd > g_pts[-1][0] and xd < x1:
                        g_pts.append((xd, igp_arrival_exact(dist, speeds, p_bounds, ax)))

    g_pts = clip_y_upper(g_pts, l_v)
    if not g_pts:
        return []
    if is_depot_return:
        return prune_collinear(g_pts)

    res: List[Tuple[Fraction, Fraction]] = []
    for idx, (d, g) in enumerate(g_pts):
        if idx > 0:
            d0, g0 = g_pts[idx - 1]
            if g0 < e_v < g:
                d_cut = d0 + (e_v - g0) * (d - d0) / (g - g0)
                res.append((d_cut, e_v + s_v))
        res.append((d, (g if g > e_v else e_v) + s_v))
    return prune_collinear(res)


def verify_solution_exact(
    vrp_json_path: str,
    repo_root: str,
    routes: List[List[int]],
    reported_cost: float | None = None,
) -> Dict:
    inst = load_instance(vrp_json_path, repo_root)
    n = int(inst["num_customers"])
    num_vehicles = int(inst["num_vehicles"])
    cap = float(inst["vehicle_capacity"])
    coords = inst["coordinates"]
    dem = inst["demands"]
    serv = [_frac(s) for s in inst["service_times"]]
    tw = [(_frac(a), _frac(b)) for a, b in inst["time_windows"]]
    H = _frac(inst["horizon"][1])
    periods = inst["td"]["time_periods"]
    p_bounds = [_frac(p[0]) for p in periods] + [_frac(periods[-1][1])]
    speeds_by_cat = [[_frac(v) for v in row] for row in inst["td"]["speeds"]]
    cats = inst["_cats"]

    errors: List[str] = []
    non_empty = [r for r in routes if r]
    if len(non_empty) > num_vehicles:
        errors.append(f"Fleet size {len(non_empty)} exceeds limit {num_vehicles}")

    seen = [0] * (n + 1)
    total_dur = Fraction(0)
    route_details = []

    for r_idx, rt in enumerate(non_empty):
        load = 0.0
        for u in rt:
            if u < 1 or u > n:
                errors.append(f"Route {r_idx + 1}: invalid customer ID {u}")
                continue
            seen[u] += 1
            load += float(dem[u])
        if load > cap + 1e-9:
            errors.append(f"Route {r_idx + 1}: load {load} > capacity {cap}")

        f_pts: List[Tuple[Fraction, Fraction]] = [(Fraction(0), Fraction(0)), (H, H)]
        prev = 0
        feasible = True
        for u in rt:
            dist = _frac(math.hypot(coords[prev][0] - coords[u][0], coords[prev][1] - coords[u][1]))
            cat = int(cats[prev][u])
            f_pts = compose_leg_exact(
                f_pts, dist, speeds_by_cat[cat], p_bounds, H, tw[u][0], tw[u][1], serv[u], False
            )
            if not f_pts:
                errors.append(f"Route {r_idx + 1}: infeasible at customer {u}")
                feasible = False
                break
            prev = u
        if feasible:
            dist = _frac(math.hypot(coords[prev][0] - coords[0][0], coords[prev][1] - coords[0][1]))
            cat = int(cats[prev][0])
            f_pts = compose_leg_exact(
                f_pts, dist, speeds_by_cat[cat], p_bounds, H, Fraction(0), tw[0][1], Fraction(0), True
            )
            if not f_pts:
                errors.append(f"Route {r_idx + 1}: infeasible on depot return")
            else:
                best_dur = None
                best_dep = None
                for d, ret in f_pts:
                    dur = ret - d
                    if best_dur is None or dur < best_dur:
                        best_dur = dur
                        best_dep = d
                assert best_dur is not None and best_dep is not None
                total_dur += best_dur
                route_details.append((float(best_dep), float(best_dur)))

    missing = [u for u in range(1, n + 1) if seen[u] == 0]
    dups = [u for u in range(1, n + 1) if seen[u] > 1]
    if missing:
        errors.append(f"Missing {len(missing)} customers (first 5: {missing[:5]})")
    if dups:
        errors.append(f"Duplicate {len(dups)} customers (first 5: {dups[:5]})")

    cost_float = float(total_dur)
    diff_reported = abs(cost_float - reported_cost) if reported_cost is not None else None
    if diff_reported is not None and diff_reported > 1e-6:
        errors.append(f"Reported cost {reported_cost} differs from exact {cost_float} by {diff_reported:.3e}")

    return {
        "feasible": len(errors) == 0,
        "errors": errors,
        "num_routes": len(non_empty),
        "exact_cost_float": cost_float,
        "exact_cost_numerator": total_dur.numerator,
        "exact_cost_denominator": total_dur.denominator,
        "reported_cost": reported_cost,
        "abs_diff_vs_reported": diff_reported,
    }


def main() -> int:
    if len(sys.argv) < 4:
        print("Usage: independent_tdvrptw_checker.py <vrp.json> <repo_root> <solution.sol>")
        return 2
    vrp_path, repo_root, sol_path = sys.argv[1], sys.argv[2], sys.argv[3]
    routes, rep_cost = parse_sol_file(sol_path)
    res = verify_solution_exact(vrp_path, repo_root, routes, rep_cost)
    print(json.dumps(res, indent=2))
    return 0 if res["feasible"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
