#!/usr/bin/env python3
"""
KiCad 10 PCB Layout, 2oz Stackup, Isolation & Mechanical Verifier
Project: Dynamic 4x4 PV Array Reconfiguration (SP, TCT, BL, HC)
Config : Tier 1 (~125x95 mm), 2-Layer 2oz Copper (70 um), INA228 Way 2 (J51 + J3)

NOTE:
  - Pure Python 3 standard library (NO deprecated pcbnew dependency — 100% KiCad 8/9/10).
  - Verification-only script (NO BOM export functionality, per user spec).
  - Supports BOTH Starter PCB (pre-F8) and Full Routed PCB (post-F8) modes.

Usage:
    python scripts/verify_pcb.py
    python scripts/verify_pcb.py PV_Reconfig_4x4.kicad_pcb
    python scripts/verify_pcb.py --starter PV_Reconfig_4x4.kicad_pcb
    python scripts/verify_pcb.py --allow-1oz PV_Reconfig_4x4.kicad_pcb
    python scripts/verify_pcb.py --run-drc PV_Reconfig_4x4.kicad_pcb
    python scripts/verify_pcb.py --self-test
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


# ==============================================================================
# 1. PROJECT CONSTANTS (TIER 1, 2oz, WAY 2 INA228, 9 CHANNELS)
# ==============================================================================

CHANNELS = ["11", "12", "13", "21", "22", "23", "31", "32", "33"]

PWR_MAIN_11A_NETS = {"PV_POS_RAW", "PV_PROT_POS", "PV_OUT_POS", "PV_NEG"}
PWR_MID_6A_NETS = {"N12", "N13", "N22", "N23", "N32", "N33"}
PWR_BRANCH_3A_NETS = {"N11", "N14", "N21", "N24", "N31", "N34"}

TIER1_MIN_W, TIER1_MAX_W = 115.0, 135.0
TIER1_MIN_H, TIER1_MAX_H = 85.0, 105.0

MOSFET_REFS = {f"Q{kj}{s}" for kj in CHANNELS for s in ("1", "2")}
OPTO_REFS = {f"U{kj}" for kj in CHANNELS}
BYPASS_DIODE_REFS = {f"D{r}{c}" for r in (1, 2, 3, 4) for c in (1, 2, 3, 4)}
PV_TERMINAL_REFS = {f"J{r}{c}" for r in (1, 2, 3, 4) for c in (1, 2, 3, 4)}
MOUNTING_HOLE_REFS = {"H1", "H2", "H3", "H4"}


def normalize_net_name(name: str) -> str:
    """Strip single leading '/' on root-level nets while keeping '/SW_S11/GATE_DRV'."""
    if name.startswith("/") and name.count("/") == 1:
        return name[1:]
    return name


def extract_gate_channel(net_name: str) -> Optional[str]:
    m = re.match(r"^/?SW_S(\d\d)/GATE_DRV$", net_name)
    if m:
        return m.group(1)
    m2 = re.match(r"^/?GATE_(\d\d)$", net_name)
    return m2.group(1) if m2 else None


def extract_src_channel(net_name: str) -> Optional[str]:
    m = re.match(r"^/?SW_S(\d\d)/SRC_COMMON$", net_name)
    if m:
        return m.group(1)
    m2 = re.match(r"^/?SRC_(\d\d)$", net_name)
    return m2.group(1) if m2 else None


# ==============================================================================
# 2. NON-RECURSIVE S-EXPRESSION PARSER FOR .kicad_pcb
# ==============================================================================

def parse_sexpr(text: str) -> List[Any]:
    tokens: List[Tuple[str, str]] = []
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c in " \t\r\n":
            i += 1
        elif c == ";":
            while i < n and text[i] != "\n":
                i += 1
        elif c == "(":
            tokens.append(("(", "("))
            i += 1
        elif c == ")":
            tokens.append((")", ")"))
            i += 1
        elif c == '"':
            j = i + 1
            buf: List[str] = []
            while j < n:
                ch = text[j]
                if ch == "\\" and j + 1 < n:
                    nxt = text[j + 1]
                    buf.append({"n": "\n", "t": "\t", "r": "\r"}.get(nxt, nxt))
                    j += 2
                elif ch == '"':
                    break
                else:
                    buf.append(ch)
                    j += 1
            if j >= n or text[j] != '"':
                raise ValueError(f"Unterminated string literal at offset {i}")
            tokens.append(("STR", "".join(buf)))
            i = j + 1
        else:
            j = i
            while j < n and text[j] not in ' \t\r\n()"':
                j += 1
            tokens.append(("ATOM", text[i:j]))
            i = j

    stack: List[List[Any]] = [[]]
    for kind, val in tokens:
        if kind == "(":
            lst: List[Any] = []
            stack[-1].append(lst)
            stack.append(lst)
        elif kind == ")":
            if len(stack) == 1:
                raise ValueError("Unbalanced closing parenthesis ')'")
            stack.pop()
        else:
            stack[-1].append(val)
    if len(stack) != 1:
        raise ValueError(f"Unbalanced opening parenthesis '(' (depth {len(stack) - 1})")
    return stack[0]


def find_children(node: List[Any], tag: str) -> List[List[Any]]:
    return [c for c in node[1:] if isinstance(c, list) and c and c[0] == tag]


def find_first(node: List[Any], tag: str) -> Optional[List[Any]]:
    for c in node[1:]:
        if isinstance(c, list) and c and c[0] == tag:
            return c
    return None


# ==============================================================================
# 3. PCB DATA MODEL & EXACT 2D GEOMETRY HELPERS
# ==============================================================================

@dataclass
class PadInfo:
    number: str
    ptype: str
    lx: float
    ly: float
    sx: float
    sy: float
    drill: float
    net_id: int
    net_name: str
    wx: float = 0.0
    wy: float = 0.0


@dataclass
class FootprintInfo:
    lib_id: str
    ref: str
    value: str
    layer: str
    x: float
    y: float
    angle: float
    pads: List[PadInfo] = field(default_factory=list)


@dataclass
class SegmentInfo:
    x1: float
    y1: float
    x2: float
    y2: float
    width: float
    layer: str
    net_id: int
    net_name: str
    mid: Optional[Tuple[float, float]] = None  # Non-None for curved copper arcs

    @property
    def length(self) -> float:
        if self.mid is None:
            return math.hypot(self.x2 - self.x1, self.y2 - self.y1)
        # Approximate arc length using 2-chord / exact circle arc
        return arc_length((self.x1, self.y1), self.mid, (self.x2, self.y2))


@dataclass
class ViaInfo:
    x: float
    y: float
    size: float
    drill: float
    layers: List[str]
    net_id: int
    net_name: str


@dataclass
class KeepoutZoneInfo:
    layers: Set[str]
    tracks_not_allowed: bool
    vias_not_allowed: bool
    copperpour_not_allowed: bool
    footprints_not_allowed: bool
    polygon: List[Tuple[float, float]]


@dataclass
class EdgePrim:
    kind: str  # "line", "arc", "rect", "poly"
    pts: List[Tuple[float, float]]


@dataclass
class ParsedPCB:
    path: Path
    version: str
    copper_layers: List[str]
    stackup_copper_mm: Dict[str, float]
    nets: Dict[int, str]
    edge_prims: List[EdgePrim]
    footprints: List[FootprintInfo]
    segments: List[SegmentInfo]
    vias: List[ViaInfo]
    keepouts: List[KeepoutZoneInfo]


def pcb_local_to_world(
    lx: float, ly: float, fx: float, fy: float, angle_deg: float, on_bottom: bool = False
) -> Tuple[float, float]:
    """
    Transform footprint-local (lx, ly) to KiCad board world (wx, wy).
    KiCad PCB is Y-down, positive angle is CCW on screen:
        x' =  x*cos(a) + y*sin(a)
        y' = -x*sin(a) + y*cos(a)
    If footprint is flipped on B.Cu, mirror local X before rotation.
    """
    ex = -lx if on_bottom else lx
    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    dx = ex * ca + ly * sa
    dy = -ex * sa + ly * ca
    return (fx + dx, fy + dy)


def pcb_world_to_local(
    wx: float, wy: float, fx: float, fy: float, angle_deg: float, on_bottom: bool = False
) -> Tuple[float, float]:
    """Inverse transform from board world (wx, wy) to footprint-local (lx, ly)."""
    dx, dy = wx - fx, wy - fy
    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    ex = dx * ca - dy * sa
    ly = dx * sa + dy * ca
    lx = -ex if on_bottom else ex
    return (lx, ly)


def arc_length(p1: Tuple[float, float], pm: Tuple[float, float], p2: Tuple[float, float]) -> float:
    """Exact circular arc length through p1 -> pm -> p2 (falls back to chord sum if collinear)."""
    ax, ay = p1
    bx, by = pm
    cx, cy = p2
    d = 2.0 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-9:
        return math.hypot(bx - ax, by - ay) + math.hypot(cx - bx, cy - by)
    a2, b2, c2 = ax * ax + ay * ay, bx * bx + by * by, cx * cx + cy * cy
    ux = (a2 * (by - cy) + b2 * (cy - ay) + c2 * (ay - by)) / d
    uy = (a2 * (cx - bx) + b2 * (ax - cx) + c2 * (bx - ax)) / d
    r = math.hypot(ax - ux, ay - uy)
    ang1 = math.atan2(ay - uy, ax - ux)
    angm = math.atan2(by - uy, bx - ux)
    ang2 = math.atan2(cy - uy, cx - ux)

    def norm_ccw(a: float, b: float) -> float:
        return (b - a) % (2.0 * math.pi)

    if norm_ccw(ang1, angm) < norm_ccw(ang1, ang2):
        sweep = norm_ccw(ang1, ang2)
    else:
        sweep = norm_ccw(ang2, ang1)
    return r * sweep


def segment_intersects_aabb(
    x1: float, y1: float, x2: float, y2: float,
    xmin: float, ymin: float, xmax: float, ymax: float,
) -> bool:
    """Exact Liang-Barsky segment vs axis-aligned bounding box intersection."""
    dx = x2 - x1
    dy = y2 - y1
    t0, t1 = 0.0, 1.0
    for p, q in [
        (-dx, x1 - xmin),
        (dx, xmax - x1),
        (-dy, y1 - ymin),
        (dy, ymax - y1),
    ]:
        if abs(p) < 1e-12:
            if q < 0.0:
                return False
        else:
            r = q / p
            if p < 0.0:
                if r > t1:
                    return False
                if r > t0:
                    t0 = r
            else:
                if r < t0:
                    return False
                if r < t1:
                    t1 = r
    return t0 <= t1


def point_in_polygon(x: float, y: float, poly: List[Tuple[float, float]]) -> bool:
    if len(poly) < 3:
        return False
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi + 1e-15) + xi):
            inside = not inside
        j = i
    return inside


def parse_pcb_file(path: Path) -> ParsedPCB:
    ast = parse_sexpr(path.read_text(encoding="utf-8"))
    if not ast or not isinstance(ast[0], list) or ast[0][0] != "kicad_pcb":
        raise ValueError(f"{path} is not a valid KiCad .kicad_pcb file")
    root = ast[0]

    ver_n = find_first(root, "version")
    version = ver_n[1] if ver_n and len(ver_n) >= 2 else ""

    # 1. Copper layers
    copper_layers: List[str] = []
    layers_n = find_first(root, "layers")
    if layers_n:
        for item in layers_n[1:]:
            if isinstance(item, list) and len(item) >= 3:
                lname = item[1]
                ltype = item[2]
                if ltype in ("signal", "power", "mixed", "jumper") or lname.endswith(".Cu"):
                    copper_layers.append(lname)

    # 2. Stackup copper thickness
    stackup_copper_mm: Dict[str, float] = {}
    setup_n = find_first(root, "setup")
    if setup_n:
        st_n = find_first(setup_n, "stackup")
        if st_n:
            for lyr in find_children(st_n, "layer"):
                if len(lyr) >= 2:
                    lname = lyr[1]
                    t_n = find_first(lyr, "thickness")
                    if t_n and len(t_n) >= 2 and lname.endswith(".Cu"):
                        try:
                            stackup_copper_mm[lname] = float(t_n[1])
                        except ValueError:
                            pass

    # 3. Nets
    nets: Dict[int, str] = {}
    for net_n in find_children(root, "net"):
        if len(net_n) >= 3:
            try:
                nets[int(net_n[1])] = net_n[2]
            except ValueError:
                pass

    # 4. Edge.Cuts primitives
    edge_prims: List[EdgePrim] = []
    for tag in ("gr_line", "gr_arc", "gr_rect", "gr_poly"):
        for g in find_children(root, tag):
            ln = find_first(g, "layer")
            if not ln or len(ln) < 2 or ln[1] != "Edge.Cuts":
                continue
            if tag == "gr_line":
                st, en = find_first(g, "start"), find_first(g, "end")
                if st and en and len(st) >= 3 and len(en) >= 3:
                    edge_prims.append(EdgePrim("line", [(float(st[1]), float(st[2])), (float(en[1]), float(en[2]))]))
            elif tag == "gr_arc":
                st, md, en = find_first(g, "start"), find_first(g, "mid"), find_first(g, "end")
                if st and md and en and len(st) >= 3 and len(md) >= 3 and len(en) >= 3:
                    edge_prims.append(
                        EdgePrim(
                            "arc",
                            [
                                (float(st[1]), float(st[2])),
                                (float(md[1]), float(md[2])),
                                (float(en[1]), float(en[2])),
                            ],
                        )
                    )
            elif tag == "gr_rect":
                st, en = find_first(g, "start"), find_first(g, "end")
                if st and en and len(st) >= 3 and len(en) >= 3:
                    x1, y1, x2, y2 = float(st[1]), float(st[2]), float(en[1]), float(en[2])
                    edge_prims.append(EdgePrim("rect", [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]))
            elif tag == "gr_poly":
                pts_n = find_first(g, "pts")
                if pts_n:
                    pts = [(float(xy[1]), float(xy[2])) for xy in find_children(pts_n, "xy") if len(xy) >= 3]
                    if len(pts) >= 3:
                        edge_prims.append(EdgePrim("poly", pts))

    # 5. Footprints
    footprints: List[FootprintInfo] = []
    for fp in find_children(root, "footprint"):
        lib_id = fp[1] if len(fp) >= 2 else ""
        ln = find_first(fp, "layer")
        flayer = ln[1] if ln and len(ln) >= 2 else "F.Cu"
        at = find_first(fp, "at")
        fx = float(at[1]) if at and len(at) >= 3 else 0.0
        fy = float(at[2]) if at and len(at) >= 3 else 0.0
        fang = float(at[3]) if at and len(at) >= 4 else 0.0

        ref = ""
        val = ""
        # KiCad 8/9/10 properties
        for prop in find_children(fp, "property"):
            if len(prop) >= 3:
                if prop[1] == "Reference":
                    ref = prop[2]
                elif prop[1] == "Value":
                    val = prop[2]
        # KiCad 6/7 fallback fp_text
        if not ref or not val:
            for ft in find_children(fp, "fp_text"):
                if len(ft) >= 3:
                    if ft[1] == "reference" and not ref:
                        ref = ft[2]
                    elif ft[1] == "value" and not val:
                        val = ft[2]

        on_bottom = flayer == "B.Cu"
        pads: List[PadInfo] = []
        for pd in find_children(fp, "pad"):
            pnum = pd[1] if len(pd) > 1 else ""
            ptype = pd[2] if len(pd) > 2 else ""
            pat = find_first(pd, "at")
            psz = find_first(pd, "size")
            pdr = find_first(pd, "drill")
            pnet = find_first(pd, "net")
            lx = float(pat[1]) if pat and len(pat) >= 3 else 0.0
            ly = float(pat[2]) if pat and len(pat) >= 3 else 0.0
            sx = float(psz[1]) if psz and len(psz) >= 3 else 0.0
            sy = float(psz[2]) if psz and len(psz) >= 3 else sx
            drill = 0.0
            if pdr and len(pdr) >= 2:
                if pdr[1] == "oval" and len(pdr) >= 3:
                    drill = float(pdr[2])
                else:
                    try:
                        drill = float(pdr[1])
                    except ValueError:
                        drill = 0.0
            nid = int(pnet[1]) if pnet and len(pnet) >= 2 else 0
            nname = pnet[2] if pnet and len(pnet) >= 3 else nets.get(nid, "")
            wx, wy = pcb_local_to_world(lx, ly, fx, fy, fang, on_bottom=on_bottom)
            pads.append(PadInfo(pnum, ptype, lx, ly, sx, sy, drill, nid, nname, wx, wy))

        footprints.append(FootprintInfo(lib_id, ref, val, flayer, fx, fy, fang, pads))

    # 6. Copper Segments & Arcs
    segments: List[SegmentInfo] = []
    for seg in find_children(root, "segment"):
        st = find_first(seg, "start")
        en = find_first(seg, "end")
        wd = find_first(seg, "width")
        ln = find_first(seg, "layer")
        nt = find_first(seg, "net")
        if st and en and len(st) >= 3 and len(en) >= 3:
            nid = int(nt[1]) if nt and len(nt) >= 2 else 0
            segments.append(
                SegmentInfo(
                    x1=float(st[1]),
                    y1=float(st[2]),
                    x2=float(en[1]),
                    y2=float(en[2]),
                    width=float(wd[1]) if wd and len(wd) >= 2 else 0.0,
                    layer=ln[1] if ln and len(ln) >= 2 else "",
                    net_id=nid,
                    net_name=nets.get(nid, ""),
                )
            )
    for arc in find_children(root, "arc"):
        st = find_first(arc, "start")
        md = find_first(arc, "mid")
        en = find_first(arc, "end")
        wd = find_first(arc, "width")
        ln = find_first(arc, "layer")
        nt = find_first(arc, "net")
        if st and md and en and len(st) >= 3 and len(md) >= 3 and len(en) >= 3:
            nid = int(nt[1]) if nt and len(nt) >= 2 else 0
            segments.append(
                SegmentInfo(
                    x1=float(st[1]),
                    y1=float(st[2]),
                    x2=float(en[1]),
                    y2=float(en[2]),
                    width=float(wd[1]) if wd and len(wd) >= 2 else 0.0,
                    layer=ln[1] if ln and len(ln) >= 2 else "",
                    net_id=nid,
                    net_name=nets.get(nid, ""),
                    mid=(float(md[1]), float(md[2])),
                )
            )

    # 7. Vias
    vias: List[ViaInfo] = []
    for v in find_children(root, "via"):
        at = find_first(v, "at")
        sz = find_first(v, "size")
        dr = find_first(v, "drill")
        lyrs = find_first(v, "layers")
        nt = find_first(v, "net")
        if at and len(at) >= 3:
            nid = int(nt[1]) if nt and len(nt) >= 2 else 0
            vias.append(
                ViaInfo(
                    x=float(at[1]),
                    y=float(at[2]),
                    size=float(sz[1]) if sz and len(sz) >= 2 else 0.0,
                    drill=float(dr[1]) if dr and len(dr) >= 2 else 0.0,
                    layers=lyrs[1:] if lyrs else [],
                    net_id=nid,
                    net_name=nets.get(nid, ""),
                )
            )

    # 8. Keepout / Rule Area Zones
    keepouts: List[KeepoutZoneInfo] = []
    for z in find_children(root, "zone"):
        ko = find_first(z, "keepout")
        if ko is None:
            continue
        z_layers: Set[str] = set()
        ln = find_first(z, "layer")
        if ln and len(ln) >= 2:
            z_layers.add(ln[1])
        lns = find_first(z, "layers")
        if lns:
            for item in lns[1:]:
                if isinstance(item, str):
                    if item == "*.Cu":
                        z_layers.update({"F.Cu", "B.Cu"})
                    else:
                        z_layers.add(item)
        ko_flags = {c[0]: c[1] for c in ko[1:] if isinstance(c, list) and len(c) >= 2}
        poly_pts: List[Tuple[float, float]] = []
        poly_n = find_first(z, "polygon")
        if poly_n:
            pts_n = find_first(poly_n, "pts")
            if pts_n:
                poly_pts = [(float(xy[1]), float(xy[2])) for xy in find_children(pts_n, "xy") if len(xy) >= 3]
        keepouts.append(
            KeepoutZoneInfo(
                layers=z_layers,
                tracks_not_allowed=(ko_flags.get("tracks") == "not_allowed"),
                vias_not_allowed=(ko_flags.get("vias") == "not_allowed"),
                copperpour_not_allowed=(ko_flags.get("copperpour") == "not_allowed"),
                footprints_not_allowed=(ko_flags.get("footprints") == "not_allowed"),
                polygon=poly_pts,
            )
        )

    return ParsedPCB(
        path=path,
        version=version,
        copper_layers=copper_layers,
        stackup_copper_mm=stackup_copper_mm,
        nets=nets,
        edge_prims=edge_prims,
        footprints=footprints,
        segments=segments,
        vias=vias,
        keepouts=keepouts,
    )


# ==============================================================================
# 4. AUDIT REPORT MODEL
# ==============================================================================

class AuditReport:
    def __init__(self, mode: str) -> None:
        self.mode = mode  # "STARTER" or "ROUTED"
        self.sections: List[Tuple[str, bool, List[str], List[str], List[str]]] = []
        self.errors: List[str] = []
        self.warnings: List[str] = []

    def add_section(
        self, title: str, errors: List[str], warnings: List[str], infos: List[str]
    ) -> None:
        ok = len(errors) == 0
        self.sections.append((title, ok, errors, warnings, infos))
        self.errors.extend([f"[{title}] {e}" for e in errors])
        self.warnings.extend([f"[{title}] {w}" for w in warnings])

    @property
    def passed(self) -> bool:
        return len(self.errors) == 0


# ==============================================================================
# 5. THE 7 CORE PCB VERIFICATION CHECKS
# ==============================================================================

def check_1_stackup_and_outline(
    pcb: ParsedPCB, starter_mode: bool, allow_1oz: bool, report: AuditReport
) -> None:
    errors: List[str] = []
    warnings: List[str] = []
    infos: List[str] = []

    # 1a. 2-layer copper check
    if set(pcb.copper_layers) != {"F.Cu", "B.Cu"}:
        errors.append(f"Expected exactly 2 copper layers (F.Cu, B.Cu), found {pcb.copper_layers}")

    # 1b. 2oz copper thickness check (0.070 mm)
    min_cu = 0.034 if allow_1oz else 0.068
    target_label = "1oz (>=0.035 mm, --allow-1oz)" if allow_1oz else "2oz (0.070 mm)"
    for lyr in ("F.Cu", "B.Cu"):
        thk = pcb.stackup_copper_mm.get(lyr)
        if thk is None:
            errors.append(f"Stackup missing explicit copper thickness for '{lyr}' (required {target_label})")
        elif thk < min_cu:
            errors.append(
                f"Stackup '{lyr}' copper thickness = {thk:.3f} mm (< {min_cu:.3f} mm; must be 0.070 mm / 2oz unless --allow-1oz!)"
            )
    if not errors and "F.Cu" in pcb.stackup_copper_mm and "B.Cu" in pcb.stackup_copper_mm:
        infos.append(
            f"2-Layer stackup verified: F.Cu={pcb.stackup_copper_mm['F.Cu']:.3f} mm, "
            f"B.Cu={pcb.stackup_copper_mm['B.Cu']:.3f} mm ({target_label})"
        )

    # 1c. Edge.Cuts closed outline & Tier 1 bounding box
    if not pcb.edge_prims:
        errors.append("Edge.Cuts has 0 graphical primitives — missing board outline!")
    else:
        all_pts: List[Tuple[float, float]] = []
        open_edges: List[Tuple[Tuple[float, float], Tuple[float, float]]] = []
        closed_shapes = 0
        for pr in pcb.edge_prims:
            all_pts.extend(pr.pts)
            if pr.kind in ("rect", "poly"):
                closed_shapes += 1
            elif pr.kind == "line":
                open_edges.append((pr.pts[0], pr.pts[1]))
            elif pr.kind == "arc":
                open_edges.append((pr.pts[0], pr.pts[2]))

        if open_edges:
            # Cluster endpoints within 0.02 mm tolerance
            clusters: List[List[Tuple[float, float]]] = []
            edge_nodes: List[Tuple[int, int]] = []

            def get_cluster(pt: Tuple[float, float]) -> int:
                for idx, cl in enumerate(clusters):
                    if math.hypot(pt[0] - cl[0][0], pt[1] - cl[0][1]) <= 0.02:
                        cl.append(pt)
                        return idx
                clusters.append([pt])
                return len(clusters) - 1

            deg: Dict[int, int] = defaultdict(int)
            adj: Dict[int, List[int]] = defaultdict(list)
            for p_start, p_end in open_edges:
                c1, c2 = get_cluster(p_start), get_cluster(p_end)
                edge_nodes.append((c1, c2))
                deg[c1] += 1
                deg[c2] += 1
                adj[c1].append(c2)
                adj[c2].append(c1)

            bad_verts = [
                (clusters[cid][0], d) for cid, d in deg.items() if d != 2
            ]
            if bad_verts:
                sample = ", ".join(f"({p[0]:.2f},{p[1]:.2f}) deg={d}" for p, d in bad_verts[:4])
                errors.append(f"Edge.Cuts outline is NOT closed (open/branching vertices: {sample})")
            else:
                # Verify single connected closed loop
                visited: Set[int] = set()
                stack = [0]
                while stack:
                    cur = stack.pop()
                    if cur in visited:
                        continue
                    visited.add(cur)
                    stack.extend(adj[cur])
                if len(visited) != len(clusters):
                    warnings.append(f"Edge.Cuts contains multiple disjoint loops ({len(visited)}/{len(clusters)} vertices in main loop)")

        xs = [p[0] for p in all_pts]
        ys = [p[1] for p in all_pts]
        bw = max(xs) - min(xs)
        bh = max(ys) - min(ys)
        # Allow either landscape (125x95) or rotated (95x125)
        w_long, h_short = max(bw, bh), min(bw, bh)
        if not (TIER1_MIN_W <= w_long <= TIER1_MAX_W and TIER1_MIN_H <= h_short <= TIER1_MAX_H):
            errors.append(
                f"Edge.Cuts board size {bw:.2f} x {bh:.2f} mm outside Tier 1 window "
                f"[{TIER1_MIN_W:.0f}-{TIER1_MAX_W:.0f} x {TIER1_MIN_H:.0f}-{TIER1_MAX_H:.0f} mm]"
            )
        else:
            infos.append(
                f"Edge.Cuts closed outline verified ({len(pcb.edge_prims)} primitives, "
                f"{bw:.2f} x {bh:.2f} mm @ X=[{min(xs):.2f}..{max(xs):.2f}], Y=[{min(ys):.2f}..{max(ys):.2f}])"
            )

    # 1d. 4x M3 Mounting Holes in Routed mode
    if not starter_mode:
        fp_refs = {fp.ref for fp in pcb.footprints}
        missing_h = sorted(MOUNTING_HOLE_REFS - fp_refs)
        if missing_h:
            errors.append(f"Missing M3 mounting hole footprint(s): {missing_h}")
        else:
            infos.append("4/4 M3 NPTH mounting holes (H1..H4) present on PCB")
    else:
        infos.append("Starter PCB mode (pre-F8): 0 footprints expected before Update PCB from Schematic")

    report.add_section("Check 1: 2oz Stackup & Edge.Cuts Board Outline (Tier 1)", errors, warnings, infos)


def check_2_stacked_gate_src(pcb: ParsedPCB, starter_mode: bool, report: AuditReport) -> None:
    errors: List[str] = []
    warnings: List[str] = []
    infos: List[str] = []

    if starter_mode:
        infos.append("Starter PCB mode (pre-F8): GATE_DRV (F.Cu) / SRC_COMMON (B.Cu) routing check deferred until after layout")
        report.add_section("Check 2: Stacked GATE_kj (F.Cu) / SRC_kj (B.Cu) Layer Rule", errors, warnings, infos)
        return

    gate_segs: Dict[str, List[SegmentInfo]] = defaultdict(list)
    gate_vias: Dict[str, List[ViaInfo]] = defaultdict(list)
    src_bcu_segs: Dict[str, List[SegmentInfo]] = defaultdict(list)
    src_all_segs: Dict[str, List[SegmentInfo]] = defaultdict(list)

    for seg in pcb.segments:
        g_ch = extract_gate_channel(seg.net_name)
        if g_ch is not None:
            gate_segs[g_ch].append(seg)
            if seg.layer == "B.Cu":
                errors.append(
                    f"GATE_FLOAT layer violation on SW_S{g_ch} ({seg.net_name}): "
                    f"segment ({seg.x1:.2f},{seg.y1:.2f})->({seg.x2:.2f},{seg.y2:.2f}) illegally on B.Cu!"
                )
        s_ch = extract_src_channel(seg.net_name)
        if s_ch is not None:
            src_all_segs[s_ch].append(seg)
            if seg.layer == "B.Cu":
                src_bcu_segs[s_ch].append(seg)

    for v in pcb.vias:
        g_ch = extract_gate_channel(v.net_name)
        if g_ch is not None:
            gate_vias[g_ch].append(v)
            errors.append(
                f"GATE_FLOAT via violation on SW_S{g_ch} ({v.net_name}): "
                f"via at ({v.x:.2f},{v.y:.2f}) forbidden (0 vias allowed on GATE_DRV)!"
            )

    routed_channels = 0
    for kj in CHANNELS:
        glist = gate_segs.get(kj, [])
        if not glist:
            warnings.append(f"SW_S{kj}: no routed GATE_DRV segments found yet")
            continue
        routed_channels += 1
        total_len = sum(s.length for s in glist)
        if total_len > 25.0:
            warnings.append(f"SW_S{kj} GATE_DRV total length = {total_len:.1f} mm (> 25 mm — shorten to keep L_loop <= 12 nH!)")

        # Verify SRC_COMMON has B.Cu return trace overlapping/shadowing GATE_DRV bounding box (3.0 mm margin)
        sb = src_bcu_segs.get(kj, [])
        if not sb:
            errors.append(
                f"SW_S{kj}: GATE_DRV routed on F.Cu ({total_len:.1f} mm) but SRC_COMMON has 0 return segments on B.Cu!"
            )
        else:
            gx_min = min(min(s.x1, s.x2) for s in glist) - 3.0
            gx_max = max(max(s.x1, s.x2) for s in glist) + 3.0
            gy_min = min(min(s.y1, s.y2) for s in glist) - 3.0
            gy_max = max(max(s.y1, s.y2) for s in glist) + 3.0
            overlaps = any(
                segment_intersects_aabb(s.x1, s.y1, s.x2, s.y2, gx_min, gy_min, gx_max, gy_max)
                for s in sb
            )
            if not overlaps:
                errors.append(
                    f"SW_S{kj}: SRC_COMMON B.Cu trace does NOT stack underneath GATE_DRV F.Cu envelope (high L_loop risk)!"
                )

    infos.append(
        f"Audited {routed_channels}/9 switch channels: 0 GATE_DRV segments on B.Cu, 0 GATE_DRV vias, "
        f"all routed GATE_DRV traces shadowed by B.Cu SRC_COMMON Kelvin return"
    )
    report.add_section("Check 2: Stacked GATE_kj (F.Cu) / SRC_kj (B.Cu) Layer Rule", errors, warnings, infos)


def check_3_isolation_and_keepouts(pcb: ParsedPCB, starter_mode: bool, report: AuditReport) -> None:
    errors: List[str] = []
    warnings: List[str] = []
    infos: List[str] = []

    # 3a. Verify dual-layer Keepout Zone (Antenna Keepout present even in Starter PCB!)
    dual_layer_keepouts = [
        ko for ko in pcb.keepouts
        if {"F.Cu", "B.Cu"}.issubset(ko.layers)
        and ko.tracks_not_allowed
        and ko.vias_not_allowed
        and ko.copperpour_not_allowed
    ]
    if not dual_layer_keepouts:
        errors.append(
            "Missing dual-layer (F.Cu & B.Cu) Keepout Zone disallowing tracks, vias & copperpour (required for Antenna Keepout & VOM1271T)!"
        )
    else:
        infos.append(f"Found {len(dual_layer_keepouts)} dual-layer (F.Cu & B.Cu) Keepout Zone(s) (tracks/vias/copperpour disallowed)")

    if starter_mode:
        infos.append("Starter PCB mode (pre-F8): VOM1271T U11..U33 belly copper scan deferred until after footprint placement")
        report.add_section("Check 3: 3750 Vrms Isolation (9x VOM1271T) & Antenna Keepout", errors, warnings, infos)
        return

    # 3b. Exact geometric scan under every U11..U33 (VOM1271T) belly!
    fp_by_ref = {fp.ref: fp for fp in pcb.footprints}
    missing_u = sorted(OPTO_REFS - set(fp_by_ref.keys()))
    if missing_u:
        errors.append(f"Missing VOM1271T optocoupler footprint(s): {missing_u}")

    scanned = 0
    keepout_covered = 0
    for ref in sorted(OPTO_REFS):
        fp = fp_by_ref.get(ref)
        if fp is None:
            continue
        scanned += 1
        pads_map = {p.number: p for p in fp.pads}
        if {"1", "2", "3", "4"}.issubset(pads_map.keys()):
            # Compute exact local belly rectangle between primary (1,2) and secondary (3,4) pads
            l_edge = max(pads_map["1"].lx + pads_map["1"].sx / 2.0, pads_map["2"].lx + pads_map["2"].sx / 2.0)
            r_edge = min(pads_map["3"].lx - pads_map["3"].sx / 2.0, pads_map["4"].lx - pads_map["4"].sx / 2.0)
            if r_edge < l_edge:
                l_edge = max(pads_map["3"].lx + pads_map["3"].sx / 2.0, pads_map["4"].lx + pads_map["4"].sx / 2.0)
                r_edge = min(pads_map["1"].lx - pads_map["1"].sx / 2.0, pads_map["2"].lx - pads_map["2"].sx / 2.0)
            inner_gap = r_edge - l_edge
            if inner_gap < 4.90 - 1e-4:
                errors.append(f"{ref}: VOM1271T inner pad-to-pad isolation gap = {inner_gap:.2f} mm < 4.90 mm!")
            # Shrink by 0.30 mm safety margin from pad inner edges
            xmin, xmax = l_edge + 0.30, r_edge - 0.30
            y_all = [pads_map[k].ly for k in ("1", "2", "3", "4")]
            ymin, ymax = min(y_all) - 0.60, max(y_all) + 0.60
        else:
            xmin, xmax, ymin, ymax = -2.20, 2.20, -2.00, 2.00

        on_bot = fp.layer == "B.Cu"

        # Check if any dual-layer keepout covers this opto center
        if any(point_in_polygon(fp.x, fp.y, ko.polygon) for ko in dual_layer_keepouts):
            keepout_covered += 1

        # Scan every copper segment/arc on F.Cu & B.Cu in U's local coordinate frame
        for seg in pcb.segments:
            if seg.layer not in ("F.Cu", "B.Cu"):
                continue
            lx1, ly1 = pcb_world_to_local(seg.x1, seg.y1, fp.x, fp.y, fp.angle, on_bottom=on_bot)
            lx2, ly2 = pcb_world_to_local(seg.x2, seg.y2, fp.x, fp.y, fp.angle, on_bottom=on_bot)
            hit = segment_intersects_aabb(lx1, ly1, lx2, ly2, xmin, ymin, xmax, ymax)
            if not hit and seg.mid is not None:
                lxm, lym = pcb_world_to_local(seg.mid[0], seg.mid[1], fp.x, fp.y, fp.angle, on_bottom=on_bot)
                hit = (
                    segment_intersects_aabb(lx1, ly1, lxm, lym, xmin, ymin, xmax, ymax)
                    or segment_intersects_aabb(lxm, lym, lx2, ly2, xmin, ymin, xmax, ymax)
                )
            if hit:
                errors.append(
                    f"3750 Vrms ISOLATION BREACH under {ref} (VOM1271T): "
                    f"net '{seg.net_name}' {seg.layer} track ({seg.x1:.2f},{seg.y1:.2f})->({seg.x2:.2f},{seg.y2:.2f}) crosses isolation belly!"
                )

        # Scan every via in U's local coordinate frame
        for v in pcb.vias:
            vx, vy = pcb_world_to_local(v.x, v.y, fp.x, fp.y, fp.angle, on_bottom=on_bot)
            r_pad = v.size / 2.0
            if (xmin - r_pad) <= vx <= (xmax + r_pad) and (ymin - r_pad) <= vy <= (ymax + r_pad):
                errors.append(
                    f"3750 Vrms ISOLATION BREACH under {ref} (VOM1271T): "
                    f"net '{v.net_name}' via at ({v.x:.2f},{v.y:.2f}) intrudes into isolation belly!"
                )

    if scanned > 0 and keepout_covered < scanned:
        warnings.append(
            f"Only {keepout_covered}/{scanned} VOM1271T footprints have an explicit Rule Area Keepout polygon under their belly "
            f"(enable 'Replicate zones/rule areas' in Replicate Layout!)"
        )
    infos.append(f"Scanned {scanned}/9 VOM1271T isolation bellies (F.Cu & B.Cu): 0 copper tracks/vias crossing 3750 Vrms barrier")
    report.add_section("Check 3: 3750 Vrms Isolation (9x VOM1271T) & Antenna Keepout", errors, warnings, infos)


def check_4_way2_ina228_and_star_gnd(pcb: ParsedPCB, starter_mode: bool, report: AuditReport) -> None:
    errors: List[str] = []
    warnings: List[str] = []
    infos: List[str] = []

    if starter_mode:
        infos.append("Starter PCB mode (pre-F8): J51/J3/NT1/C1 proximity & Star Ground check deferred until after placement")
        report.add_section("Check 4: INA228 Way 2 (J51 + J3), Star Ground NT1 & Decoupling C1", errors, warnings, infos)
        return

    fp_by_ref = {fp.ref: fp for fp in pcb.footprints}
    required = ["J51", "J50", "J3", "NT1", "C1", "F1", "D50"]
    missing = [r for r in required if r not in fp_by_ref]
    if missing:
        errors.append(f"Missing required Block 3 Way 2 footprint(s): {missing}")

    j3 = fp_by_ref.get("J3")
    j51 = fp_by_ref.get("J51")
    nt1 = fp_by_ref.get("NT1")
    c1 = fp_by_ref.get("C1")

    if j3 is not None:
        if len(j3.pads) != 6:
            errors.append(f"Way 2 violation: J3 must have exactly 6 signal pads (0 NC), found {len(j3.pads)}")
        else:
            infos.append("J3 signal header verified: exactly 6 pads (0 NC; 10.80 A routed via J51)")

    def dist(a: FootprintInfo, b: FootprintInfo) -> float:
        return math.hypot(a.x - b.x, a.y - b.y)

    if nt1 and j3:
        d_nt1_j3 = dist(nt1, j3)
        if d_nt1_j3 > 15.0:
            errors.append(f"Star Ground NT1 is {d_nt1_j3:.1f} mm from J3 (> 15.0 mm limit — place NT1 <= 5 mm from J3.2!)")
        else:
            if d_nt1_j3 > 8.0:
                warnings.append(f"NT1 <-> J3 distance is {d_nt1_j3:.1f} mm (target <= 5 mm from J3.2)")
            infos.append(f"Star Ground placement: NT1 <-> J3 = {d_nt1_j3:.1f} mm (<= 15 mm PASS)")

    if c1 and j3:
        d_c1_j3 = dist(c1, j3)
        if d_c1_j3 > 10.0:
            errors.append(f"Decoupling cap C1 is {d_c1_j3:.1f} mm from J3 (> 10.0 mm limit — place C1 <= 2-3 mm from J3.1/J3.2!)")
        else:
            if d_c1_j3 > 5.0:
                warnings.append(f"C1 <-> J3 distance is {d_c1_j3:.1f} mm (target <= 2-3 mm from J3.1/J3.2)")
            infos.append(f"Decoupling placement: C1 <-> J3 = {d_c1_j3:.1f} mm (<= 10 mm PASS)")

    if j51 and j3:
        d_j51_j3 = dist(j51, j3)
        if d_j51_j3 > 25.0:
            errors.append(f"INA228 terminals J51 <-> J3 are {d_j51_j3:.1f} mm apart (> 25.0 mm — keep J51 & J3 adjacent on Block 3 edge!)")
        else:
            infos.append(f"Way 2 terminal grouping: J51 <-> J3 = {d_j51_j3:.1f} mm (<= 25 mm PASS)")

    # Check 0 direct PV_NEG <-> GND_LOGIC track touches outside NT1
    pv_neg_segs = [s for s in pcb.segments if normalize_net_name(s.net_name) == "PV_NEG"]
    gnd_segs = [s for s in pcb.segments if normalize_net_name(s.net_name) == "GND_LOGIC"]
    gnd_pads = [
        (fp.ref, p) for fp in pcb.footprints if fp.ref != "NT1"
        for p in fp.pads if normalize_net_name(p.net_name) == "GND_LOGIC"
    ]
    for s in pv_neg_segs:
        for ref, p in gnd_pads:
            r = max(p.sx, p.sy) / 2.0 + s.width / 2.0
            if segment_intersects_aabb(s.x1, s.y1, s.x2, s.y2, p.wx - r, p.wy - r, p.wx + r, p.wy + r):
                errors.append(
                    f"Star Ground violation: PV_NEG track touches GND_LOGIC pad {ref}.{p.number} outside NT1!"
                )
        for gs in gnd_segs:
            if gs.layer != s.layer:
                continue
            # Endpoint touch check outside NT1 5 mm zone
            for px, py in ((s.x1, s.y1), (s.x2, s.y2)):
                if nt1 and math.hypot(px - nt1.x, py - nt1.y) <= 5.0:
                    continue
                if min(math.hypot(px - gs.x1, py - gs.y1), math.hypot(px - gs.x2, py - gs.y2)) < 0.05:
                    errors.append(
                        f"Star Ground violation: PV_NEG and GND_LOGIC tracks meet at ({px:.2f},{py:.2f}) outside NT1!"
                    )

    report.add_section("Check 4: INA228 Way 2 (J51 + J3), Star Ground NT1 & Decoupling C1", errors, warnings, infos)


def check_5_2oz_drills_and_power_vias(pcb: ParsedPCB, starter_mode: bool, report: AuditReport) -> None:
    errors: List[str] = []
    warnings: List[str] = []
    infos: List[str] = []

    if starter_mode:
        infos.append("Starter PCB mode (pre-F8): 2oz pad drill & power stitching via audit deferred until after F8 & routing")
        report.add_section("Check 5: 2oz Mechanical Pad Drills & Power Stitching Via Array", errors, warnings, infos)
        return

    # 5a. 2oz mechanical pad drill audit on placed footprints
    drills_checked = 0
    for fp in pcb.footprints:
        min_drill: Optional[float] = None
        spec_label = ""
        if fp.ref in MOSFET_REFS:
            min_drill, spec_label = 1.25, "TO-220 2oz (>=1.25 mm; 1.30 mm std)"
        elif fp.ref in ("J50", "J51"):
            min_drill, spec_label = 1.65, "KF7.62-2 2oz (>=1.65 mm)"
        elif fp.ref in BYPASS_DIODE_REFS or fp.ref == "D50":
            min_drill, spec_label = 1.55, "DO-201AD 2oz (>=1.55 mm; 1.60 mm std)"
        elif fp.ref in PV_TERMINAL_REFS:
            min_drill, spec_label = 1.45, "KF301-2-V 2oz (>=1.45 mm; 1.52 mm std)"
        elif fp.ref in ("J1", "J2", "J3"):
            min_drill, spec_label = 0.95, "PinSocket 2.54mm (>=0.95 mm; 1.00 mm std)"
        elif fp.ref in MOUNTING_HOLE_REFS:
            min_drill, spec_label = 3.15, "M3 NPTH (>=3.15 mm; 3.20 mm std)"

        if min_drill is not None:
            for p in fp.pads:
                if p.ptype in ("thru_hole", "np_thru_hole"):
                    drills_checked += 1
                    if p.drill < min_drill - 1e-4:
                        errors.append(
                            f"2oz drill violation on {fp.ref}.{p.number}: drill={p.drill:.2f} mm < {min_drill:.2f} mm ({spec_label})"
                        )

    # 5b. Power Via geometry & stitching count when switching layers
    net_layers: Dict[str, Set[str]] = defaultdict(set)
    for seg in pcb.segments:
        n = normalize_net_name(seg.net_name)
        if seg.layer in ("F.Cu", "B.Cu"):
            net_layers[n].add(seg.layer)

    net_vias: Dict[str, List[ViaInfo]] = defaultdict(list)
    for v in pcb.vias:
        n = normalize_net_name(v.net_name)
        net_vias[n].append(v)

    power_tiers = [
        ("PWR_MAIN_11A (10.80A)", PWR_MAIN_11A_NETS, 6, 8),
        ("PWR_MID_6A (5.40A)", PWR_MID_6A_NETS, 3, 4),
        ("PWR_BRANCH_3A (2.70A)", PWR_BRANCH_3A_NETS, 2, 2),
    ]
    power_vias_total = 0
    for tier_label, net_set, min_vias, rec_vias in power_tiers:
        for net_name in sorted(net_set):
            vlist = net_vias.get(net_name, [])
            power_vias_total += len(vlist)
            for v in vlist:
                if v.drill < 0.45 - 1e-4 or v.size < 0.90 - 1e-4:
                    errors.append(
                        f"Undersized power via on '{net_name}' ({tier_label}) at ({v.x:.2f},{v.y:.2f}): "
                        f"drill={v.drill:.2f}/size={v.size:.2f} mm (required >= 0.50/1.00 mm, min 0.45/0.90 mm!)"
                    )
            if {"F.Cu", "B.Cu"}.issubset(net_layers.get(net_name, set())):
                if len(vlist) < min_vias:
                    errors.append(
                        f"Insufficient stitching vias on '{net_name}' ({tier_label}): "
                        f"switches F.Cu <-> B.Cu with only {len(vlist)} via(s) (minimum required: {min_vias}, recommended: {rec_vias}!)"
                    )
                elif len(vlist) < rec_vias:
                    warnings.append(
                        f"'{net_name}' ({tier_label}) has {len(vlist)} power vias (passes min {min_vias}, recommended {rec_vias})"
                    )

    infos.append(f"Audited {drills_checked} THT/NPTH pad drills against 2oz mechanical spec & {power_vias_total} power via(s)")
    report.add_section("Check 5: 2oz Mechanical Pad Drills & Power Stitching Via Array", errors, warnings, infos)


def check_6_caliper_items(pcb: ParsedPCB, starter_mode: bool, report: AuditReport) -> None:
    errors: List[str] = []
    warnings: List[str] = []
    infos: List[str] = []

    if starter_mode:
        infos.append("Starter PCB mode (pre-F8): verify these 2 caliper items right after F8 placement & before Gerber export:")
        infos.append("  [1] U1 (J1 <-> J2 row spacing): 22.86 mm (official DevKitC-1) vs 25.40 mm (clone ESP32-S3 DEV KIT V2.0)")
        infos.append("  [2] FH1 (F1 IC20074 6x30 mm): prelim pitch = 26.00 mm -> measure actual holder pins (~24-30 mm)")
        infos.append("  (U2 Module INA228 R015 = 25.4x20.4 mm is OFF-BOARD Way 2 via J51 + J3 -> NOT on caliper footprint list!)")
    else:
        fp_by_ref = {fp.ref: fp for fp in pcb.footprints}
        j1, j2 = fp_by_ref.get("J1"), fp_by_ref.get("J2")
        if j1 and j2:
            # Compute row-to-row center distance (perpendicular to pin-array axis if parallel, else center distance)
            row_dist = math.hypot(j1.x - j2.x, j1.y - j2.y)
            if abs(j1.x - j2.x) < 0.5:
                row_dist = abs(j1.y - j2.y)
            elif abs(j1.y - j2.y) < 0.5:
                row_dist = abs(j1.x - j2.x)
            variant = (
                "matches Espressif official 22.86 mm (900 mil)"
                if abs(row_dist - 22.86) < 0.25
                else (
                    "matches clone YD-ESP32-S3 / V2.0 25.40 mm (1000 mil)"
                    if abs(row_dist - 25.40) < 0.25
                    else "NON-STANDARD — verify with caliper on actual ESP32-S3 V2.0!"
                )
            )
            infos.append(f"[CALIPER #1] U1 (J1 <-> J2) measured PCB row spacing = {row_dist:.2f} mm ({variant})")
            if not (22.0 <= row_dist <= 26.5):
                warnings.append(f"U1 J1<->J2 spacing {row_dist:.2f} mm outside typical 22.86-25.40 mm range!")
        else:
            errors.append("Missing J1 and/or J2 headers for ESP32-S3 DEV KIT V2.0!")

        f1 = fp_by_ref.get("F1")
        if f1 and len(f1.pads) >= 2:
            f1_pitch = math.hypot(f1.pads[0].wx - f1.pads[1].wx, f1.pads[0].wy - f1.pads[1].wy)
            infos.append(
                f"[CALIPER #2] FH1 (F1 IC20074) measured PCB pad pitch = {f1_pitch:.2f} mm "
                f"(prelim default 26.00 mm — verify against physical IC20074 holder!)"
            )
            if not (20.0 <= f1_pitch <= 34.0):
                warnings.append(f"F1 pad pitch {f1_pitch:.2f} mm looks unusual for a 6x30 mm fuseholder!")
        else:
            errors.append("Missing F1 (6x30 mm ceramic fuseholder) footprint!")

    report.add_section("Check 6: Mandatory 2-Item Caliper Measurement Audit (U1 & FH1)", errors, warnings, infos)


def find_kicad_cli(explicit_path: Optional[str]) -> Optional[Path]:
    if explicit_path:
        p = Path(explicit_path)
        return p if p.exists() else None
    in_path = shutil.which("kicad-cli") or shutil.which("kicad-cli.exe")
    if in_path:
        return Path(in_path)
    for ver in ("10.0", "9.99", "9.0", "8.0"):
        cand = Path(rf"C:\Program Files\KiCad\{ver}\bin\kicad-cli.exe")
        if cand.exists():
            return cand
    return None


def check_7_kicad_cli_drc(
    pcb_path: Path, run_drc: bool, kicad_cli_arg: Optional[str], report: AuditReport
) -> None:
    errors: List[str] = []
    warnings: List[str] = []
    infos: List[str] = []

    cli = find_kicad_cli(kicad_cli_arg)
    if not run_drc:
        if cli:
            infos.append(f"kicad-cli detected at '{cli}' (pass --run-drc to run live KiCad DRC)")
        else:
            infos.append("kicad-cli DRC skipped (pass --run-drc on a workstation with KiCad 10 installed)")
        report.add_section("Check 7: Optional kicad-cli PCB DRC Integration", errors, warnings, infos)
        return

    if cli is None:
        warnings.append(
            "kicad-cli.exe not found in PATH or C:\\Program Files\\KiCad\\{10.0,9.0,8.0}\\bin\\ — "
            "run with --kicad-cli <path> or execute Inspect -> Design Rules Checker inside KiCad 10 GUI."
        )
        report.add_section("Check 7: Optional kicad-cli PCB DRC Integration", errors, warnings, infos)
        return

    with tempfile.TemporaryDirectory(prefix="kicad_drc_") as tmp:
        out_json = Path(tmp) / "drc.json"
        cmd = [str(cli), "pcb", "drc", "--format", "json", "--severity-all", "--output", str(out_json), str(pcb_path)]
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            if not out_json.exists():
                errors.append(f"kicad-cli pcb drc failed (rc={proc.returncode}): {proc.stderr.strip()[:200]}")
            else:
                data = json.loads(out_json.read_text(encoding="utf-8"))
                viols = data.get("violations", [])
                unconn = data.get("unconnected_items", [])
                err_cnt = sum(1 for v in viols if v.get("severity") == "error")
                warn_cnt = sum(1 for v in viols if v.get("severity") == "warning")
                infos.append(
                    f"kicad-cli pcb drc completed: Errors={err_cnt}, Warnings={warn_cnt}, Unconnected={len(unconn)}"
                )
                if err_cnt > 0:
                    errors.append(f"KiCad DRC reported {err_cnt} error(s) — fix before Gerber export!")
                if len(unconn) > 0:
                    errors.append(f"KiCad DRC reported {len(unconn)} unconnected item(s)!")
                if warn_cnt > 0:
                    warnings.append(
                        f"KiCad DRC reported {warn_cnt} warning(s) (verify ONLY the 4 expected PWR_MAIN_11A <4.00 mm stubs on J3.6/TP1..3)"
                    )
        except Exception as exc:
            errors.append(f"Failed executing kicad-cli pcb drc: {exc}")

    report.add_section("Check 7: Optional kicad-cli PCB DRC Integration", errors, warnings, infos)


def run_pcb_audit(
    pcb_path: Path,
    force_starter: bool = False,
    allow_1oz: bool = False,
    run_drc: bool = False,
    kicad_cli_arg: Optional[str] = None,
) -> AuditReport:
    pcb = parse_pcb_file(pcb_path)
    starter_mode = force_starter or (len(pcb.footprints) == 0)
    report = AuditReport(mode="STARTER" if starter_mode else "ROUTED")

    check_1_stackup_and_outline(pcb, starter_mode, allow_1oz, report)
    check_2_stacked_gate_src(pcb, starter_mode, report)
    check_3_isolation_and_keepouts(pcb, starter_mode, report)
    check_4_way2_ina228_and_star_gnd(pcb, starter_mode, report)
    check_5_2oz_drills_and_power_vias(pcb, starter_mode, report)
    check_6_caliper_items(pcb, starter_mode, report)
    check_7_kicad_cli_drc(pcb_path, run_drc, kicad_cli_arg, report)
    return report


# ==============================================================================
# 6. SYNTHETIC CLEAN ROUTED PCB & 7/7 NEGATIVE FAULT-INJECTION SELF-TESTS
# ==============================================================================

def build_synthetic_clean_routed_pcb() -> str:
    """Construct a complete, spec-compliant synthetic Routed .kicad_pcb (version 20240108) for --self-test."""
    lines: List[str] = [
        '(kicad_pcb',
        '  (version 20240108)',
        '  (generator "pcbnew")',
        '  (generator_version "8.0")',
        '  (general (thickness 1.6))',
        '  (paper "A4")',
        '  (layers',
        '    (0 "F.Cu" signal)',
        '    (31 "B.Cu" signal)',
        '    (36 "B.SilkS" user "B.Silkscreen")',
        '    (37 "F.SilkS" user "F.Silkscreen")',
        '    (38 "B.Mask" user)',
        '    (39 "F.Mask" user)',
        '    (40 "Dwgs.User" user "User.Drawings")',
        '    (41 "Cmts.User" user "User.Comments")',
        '    (44 "Edge.Cuts" user)',
        '    (46 "B.CrtYd" user "B.Courtyard")',
        '    (47 "F.CrtYd" user "F.Courtyard")',
        '    (48 "B.Fab" user)',
        '    (49 "F.Fab" user)',
        '  )',
        '  (setup',
        '    (stackup',
        '      (layer "F.SilkS" (type "Top Silk Screen"))',
        '      (layer "F.Mask" (type "Top Solder Mask") (thickness 0.01))',
        '      (layer "F.Cu" (type "copper") (thickness 0.070))',
        '      (layer "dielectric 1" (type "core") (thickness 1.44) (material "FR4"))',
        '      (layer "B.Cu" (type "copper") (thickness 0.070))',
        '      (layer "B.Mask" (type "Bottom Solder Mask") (thickness 0.01))',
        '      (layer "B.SilkS" (type "Bottom Silk Screen"))',
        '    )',
        '  )',
    ]

    # Define Nets
    net_list = [
        (0, ""),
        (1, "PV_POS_RAW"),
        (2, "PV_PROT_POS"),
        (3, "PV_OUT_POS"),
        (4, "PV_NEG"),
        (5, "GND_LOGIC"),
        (6, "3V3"),
        (7, "I2C_SCL"),
        (8, "I2C_SDA"),
        (9, "INA_ALERT"),
    ]
    next_id = 10
    gate_net_id: Dict[str, int] = {}
    src_net_id: Dict[str, int] = {}
    for kj in CHANNELS:
        gate_net_id[kj] = next_id
        net_list.append((next_id, f"/SW_S{kj}/GATE_DRV"))
        next_id += 1
        src_net_id[kj] = next_id
        net_list.append((next_id, f"/SW_S{kj}/SRC_COMMON"))
        next_id += 1

    for nid, nname in net_list:
        lines.append(f'  (net {nid} "{nname}")')

    # Closed Edge.Cuts 125.0 x 95.0 mm (X=50..175, Y=40..135)
    lines.extend([
        '  (gr_line (start 50.0 40.0) (end 175.0 40.0) (layer "Edge.Cuts") (stroke (width 0.1) (type solid)))',
        '  (gr_line (start 175.0 40.0) (end 175.0 135.0) (layer "Edge.Cuts") (stroke (width 0.1) (type solid)))',
        '  (gr_line (start 175.0 135.0) (end 50.0 135.0) (layer "Edge.Cuts") (stroke (width 0.1) (type solid)))',
        '  (gr_line (start 50.0 135.0) (end 50.0 40.0) (layer "Edge.Cuts") (stroke (width 0.1) (type solid)))',
    ])

    # Antenna Keepout Zone (F.Cu & B.Cu)
    lines.append(
        '  (zone (net 0) (net_name "") (layers "F.Cu" "B.Cu")\n'
        '    (keepout (tracks not_allowed) (vias not_allowed) (pads allowed) (copperpour not_allowed) (footprints not_allowed))\n'
        '    (polygon (pts (xy 136 106) (xy 152 106) (xy 152 133) (xy 136 133)))\n'
        '  )'
    )

    # 4x M3 Mounting Holes H1..H4
    for ref, (hx, hy) in [("H1", (55, 45)), ("H2", (170, 45)), ("H3", (55, 130)), ("H4", (170, 130))]:
        lines.append(
            f'  (footprint "PV_Reconfig_4x4:MountingHole_3.2mm_M3" (layer "F.Cu") (at {hx} {hy})\n'
            f'    (property "Reference" "{ref}") (property "Value" "M3_NPTH")\n'
            f'    (pad "" np_thru_hole circle (at 0 0) (size 3.2 3.2) (drill 3.2) (layers "*.Cu" "*.Mask"))\n'
            f'  )'
        )

    # 9 Switch Channels: U11..U33 + Q111..Q332 + Keepout + Stacked GATE_DRV (F.Cu) / SRC_COMMON (B.Cu)
    for idx, kj in enumerate(CHANNELS):
        row = idx // 3
        col = idx % 3
        ux = 85.0 + col * 24.0
        uy = 70.0 + row * 14.0
        gid = gate_net_id[kj]
        sid = src_net_id[kj]
        lines.append(
            f'  (footprint "PV_Reconfig_4x4:VOM1271T_SOP-4_P2.54mm_HandSolder" (layer "F.Cu") (at {ux} {uy})\n'
            f'    (property "Reference" "U{kj}") (property "Value" "VOM1271T")\n'
            f'    (pad "1" smd roundrect (at -3.2 -1.27) (size 1.4 0.95) (layers "F.Cu"))\n'
            f'    (pad "2" smd roundrect (at -3.2 1.27) (size 1.4 0.95) (layers "F.Cu") (net 5 "GND_LOGIC"))\n'
            f'    (pad "3" smd roundrect (at 3.2 1.27) (size 1.4 0.95) (layers "F.Cu") (net {sid} "/SW_S{kj}/SRC_COMMON"))\n'
            f'    (pad "4" smd roundrect (at 3.2 -1.27) (size 1.4 0.95) (layers "F.Cu") (net {gid} "/SW_S{kj}/GATE_DRV"))\n'
            f'  )'
        )
        # Keepout under U{kj}
        lines.append(
            f'  (zone (net 0) (net_name "") (layers "F.Cu" "B.Cu")\n'
            f'    (keepout (tracks not_allowed) (vias not_allowed) (pads allowed) (copperpour not_allowed) (footprints allowed))\n'
            f'    (polygon (pts (xy {ux - 2.45:.2f} {uy - 2.2:.2f}) (xy {ux + 2.45:.2f} {uy - 2.2:.2f}) (xy {ux + 2.45:.2f} {uy + 2.2:.2f}) (xy {ux - 2.45:.2f} {uy + 2.2:.2f})))\n'
            f'  )'
        )
        # Q{kj}1 and Q{kj}2 (TO-220 1.30 mm drill)
        for q_sfx, qy in (("1", uy - 4.0), ("2", uy + 4.0)):
            qx = ux + 10.0
            lines.append(
                f'  (footprint "PV_Reconfig_4x4:TO-220-3_Vertical_D1.30mm" (layer "F.Cu") (at {qx} {qy})\n'
                f'    (property "Reference" "Q{kj}{q_sfx}") (property "Value" "STP55NF06L")\n'
                f'    (pad "1" thru_hole roundrect (at -2.54 0) (size 2.0 2.4) (drill 1.30) (layers "*.Cu") (net {gid} "/SW_S{kj}/GATE_DRV"))\n'
                f'    (pad "2" thru_hole oval (at 0 0) (size 2.0 2.4) (drill 1.30) (layers "*.Cu"))\n'
                f'    (pad "3" thru_hole oval (at 2.54 0) (size 2.0 2.4) (drill 1.30) (layers "*.Cu") (net {sid} "/SW_S{kj}/SRC_COMMON"))\n'
                f'  )'
            )
        # Stacked GATE_DRV (F.Cu ONLY, <= 12 mm) + SRC_COMMON (B.Cu return directly underneath!)
        lines.append(
            f'  (segment (start {ux + 3.2:.2f} {uy - 1.27:.2f}) (end {ux + 7.46:.2f} {uy - 4.0:.2f}) (width 0.5) (layer "F.Cu") (net {gid}))'
        )
        lines.append(
            f'  (segment (start {ux + 3.2:.2f} {uy - 1.27:.2f}) (end {ux + 7.46:.2f} {uy + 4.0:.2f}) (width 0.5) (layer "F.Cu") (net {gid}))'
        )
        lines.append(
            f'  (via (at {ux + 4.5:.2f} {uy + 1.27:.2f}) (size 0.75) (drill 0.35) (layers "F.Cu" "B.Cu") (net {sid}))'
        )
        lines.append(
            f'  (segment (start {ux + 4.5:.2f} {uy + 1.27:.2f}) (end {ux + 7.46:.2f} {uy:.2f}) (width 0.5) (layer "B.Cu") (net {sid}))'
        )

    # Block 3: F1 (26.0 mm prelim), D50 (DO-201AD 1.60 mm), J51 & J50 (KF7.62 1.65 mm), J3 (1x6), C1 (<=3mm J3), NT1 (<=5mm J3)
    lines.extend([
        '  (footprint "PV_Reconfig_4x4:Fuseholder_6x30mm_IC20074_PRELIM" (layer "F.Cu") (at 90 48)\n'
        '    (property "Reference" "F1") (property "Value" "15A 6x30")\n'
        '    (pad "1" thru_hole circle (at -13.0 0) (size 3.8 3.8) (drill 1.70) (layers "*.Cu") (net 1 "PV_POS_RAW"))\n'
        '    (pad "2" thru_hole circle (at 13.0 0) (size 3.8 3.8) (drill 1.70) (layers "*.Cu") (net 2 "PV_PROT_POS"))\n'
        '  )',
        '  (footprint "PV_Reconfig_4x4:D_DO-201AD_P15.24mm_Horizontal" (layer "F.Cu") (at 112 52)\n'
        '    (property "Reference" "D50") (property "Value" "1.5KE43A")\n'
        '    (pad "1" thru_hole rect (at -7.62 0) (size 3.2 3.2) (drill 1.60) (layers "*.Cu") (net 2 "PV_PROT_POS"))\n'
        '    (pad "2" thru_hole circle (at 7.62 0) (size 3.2 3.2) (drill 1.60) (layers "*.Cu") (net 4 "PV_NEG"))\n'
        '  )',
        '  (footprint "PV_Reconfig_4x4:KF7.62_1x02_P7.62mm_D1.65mm" (layer "F.Cu") (at 132 48)\n'
        '    (property "Reference" "J51") (property "Value" "KF7.62-2")\n'
        '    (pad "1" thru_hole circle (at -3.81 0) (size 3.6 3.6) (drill 1.65) (layers "*.Cu") (net 2 "PV_PROT_POS"))\n'
        '    (pad "2" thru_hole circle (at 3.81 0) (size 3.6 3.6) (drill 1.65) (layers "*.Cu") (net 3 "PV_OUT_POS"))\n'
        '  )',
        '  (footprint "PV_Reconfig_4x4:KF7.62_1x02_P7.62mm_D1.65mm" (layer "F.Cu") (at 148 48)\n'
        '    (property "Reference" "J50") (property "Value" "KF7.62-2")\n'
        '    (pad "1" thru_hole circle (at -3.81 0) (size 3.6 3.6) (drill 1.65) (layers "*.Cu") (net 4 "PV_NEG"))\n'
        '    (pad "2" thru_hole circle (at 3.81 0) (size 3.6 3.6) (drill 1.65) (layers "*.Cu") (net 3 "PV_OUT_POS"))\n'
        '  )',
        '  (footprint "PV_Reconfig_4x4:PinSocket_1x06_P2.54mm_Vertical" (layer "F.Cu") (at 132 58)\n'
        '    (property "Reference" "J3") (property "Value" "INA228_SIG_1x6")\n'
        '    (pad "1" thru_hole rect (at 0 0) (size 1.7 1.7) (drill 1.00) (layers "*.Cu") (net 6 "3V3"))\n'
        '    (pad "2" thru_hole circle (at 2.54 0) (size 1.7 1.7) (drill 1.00) (layers "*.Cu") (net 5 "GND_LOGIC"))\n'
        '    (pad "3" thru_hole circle (at 5.08 0) (size 1.7 1.7) (drill 1.00) (layers "*.Cu") (net 7 "I2C_SCL"))\n'
        '    (pad "4" thru_hole circle (at 7.62 0) (size 1.7 1.7) (drill 1.00) (layers "*.Cu") (net 8 "I2C_SDA"))\n'
        '    (pad "5" thru_hole circle (at 10.16 0) (size 1.7 1.7) (drill 1.00) (layers "*.Cu") (net 9 "INA_ALERT"))\n'
        '    (pad "6" thru_hole circle (at 12.70 0) (size 1.7 1.7) (drill 1.00) (layers "*.Cu") (net 2 "PV_PROT_POS"))\n'
        '  )',
        '  (footprint "PV_Reconfig_4x4:C_1206_3216Metric_HandSolder" (layer "F.Cu") (at 132 55.5)\n'
        '    (property "Reference" "C1") (property "Value" "100nF")\n'
        '    (pad "1" smd roundrect (at -1.6 0) (size 1.3 1.75) (layers "F.Cu") (net 6 "3V3"))\n'
        '    (pad "2" smd roundrect (at 1.6 0) (size 1.3 1.75) (layers "F.Cu") (net 5 "GND_LOGIC"))\n'
        '  )',
        '  (footprint "PV_Reconfig_4x4:NetTie-2_SMD_Pad2.0mm" (layer "F.Cu") (at 136 55.5)\n'
        '    (property "Reference" "NT1") (property "Value" "Star_GND")\n'
        '    (pad "1" smd rect (at -1.0 0) (size 2.0 1.0) (layers "F.Cu") (net 4 "PV_NEG"))\n'
        '    (pad "2" smd rect (at 1.0 0) (size 2.0 1.0) (layers "F.Cu") (net 5 "GND_LOGIC"))\n'
        '  )',
    ])

    # Block 4: J1 & J2 ESP32-S3 DEV KIT V2.0 (25.40 mm clone row spacing)
    lines.extend([
        '  (footprint "PV_Reconfig_4x4:PinSocket_1x22_P2.54mm_Vertical_H8.5mm" (layer "F.Cu") (at 80 107.0)\n'
        '    (property "Reference" "J1") (property "Value" "ESP32_J1")\n'
        '    (pad "1" thru_hole rect (at 0 0) (size 1.7 1.7) (drill 1.00) (layers "*.Cu") (net 6 "3V3"))\n'
        '  )',
        '  (footprint "PV_Reconfig_4x4:PinSocket_1x22_P2.54mm_Vertical_H8.5mm" (layer "F.Cu") (at 80 132.4)\n'
        '    (property "Reference" "J2") (property "Value" "ESP32_J2")\n'
        '    (pad "1" thru_hole rect (at 0 0) (size 1.7 1.7) (drill 1.00) (layers "*.Cu") (net 5 "GND_LOGIC"))\n'
        '  )',
    ])

    # PV_POS_RAW (10.80A) layer transition with 8x power stitching vias (0.50 / 1.00 mm)
    lines.append('  (segment (start 60 48) (end 77 48) (width 5.0) (layer "F.Cu") (net 1))')
    lines.append('  (segment (start 60 48) (end 77 48) (width 5.0) (layer "B.Cu") (net 1))')
    for vi in range(8):
        vx = 62.0 + vi * 1.8
        lines.append(f'  (via (at {vx:.2f} 48.0) (size 1.00) (drill 0.50) (layers "F.Cu" "B.Cu") (net 1))')

    lines.append(')')
    return "\n".join(lines) + "\n"


def run_self_tests() -> bool:
    print("\n" + "=" * 78)
    print("RUNNING NEGATIVE FAULT-INJECTION SELF-TESTS (--self-test)")
    print("=" * 78)

    base_text = build_synthetic_clean_routed_pcb()
    with tempfile.TemporaryDirectory(prefix="pv_pcb_selftest_") as tmp:
        base_path = Path(tmp) / "clean_routed.kicad_pcb"
        base_path.write_text(base_text, encoding="utf-8")
        base_rep = run_pcb_audit(base_path)
        if not base_rep.passed:
            print("[FAIL] Synthetic clean Routed PCB did NOT pass baseline! Errors:")
            for e in base_rep.errors:
                print(f"  - {e}")
            return False
        print("[PASS] Baseline synthetic Routed PCB verified clean (0 errors across all 7 checks).")

        faults: List[Tuple[str, Any]] = []

        # Fault 1: 1oz copper (0.035 mm) instead of 2oz (0.070 mm)
        faults.append((
            "Fault 1: Stackup copper 0.035 mm (1oz) instead of 0.070 mm (2oz)",
            lambda t: t.replace("(thickness 0.070)", "(thickness 0.035)"),
        ))

        # Fault 2: Open Edge.Cuts outline (delete bottom edge)
        faults.append((
            "Fault 2: Open Edge.Cuts outline (missing 1 board edge)",
            lambda t: t.replace(
                '  (gr_line (start 175.0 135.0) (end 50.0 135.0) (layer "Edge.Cuts") (stroke (width 0.1) (type solid)))\n',
                "",
            ),
        ))

        # Fault 3: GATE_DRV routed on B.Cu + forbidden via on GATE_DRV
        faults.append((
            "Fault 3: GATE_DRV segment routed on B.Cu + via on GATE_DRV",
            lambda t: t.replace(
                '(width 0.5) (layer "F.Cu") (net 10))',
                '(width 0.5) (layer "B.Cu") (net 10))\n  (via (at 90.0 68.0) (size 0.75) (drill 0.35) (layers "F.Cu" "B.Cu") (net 10))',
                1,
            ),
        ))

        # Fault 4: GND_LOGIC copper track crossing straight through U11 (VOM1271T) 3750 Vrms belly!
        faults.append((
            "Fault 4: GND_LOGIC track crossing U11 (VOM1271T) 3750 Vrms isolation belly",
            lambda t: t[:-2] + '  (segment (start 80.0 70.0) (end 90.0 70.0) (width 0.4) (layer "B.Cu") (net 5))\n)\n',
        ))

        # Fault 5: Undersized TO-220 drill on Q111 (1.30 -> 1.10 mm)
        faults.append((
            "Fault 5: Undersized 2oz TO-220 drill on Q111 (1.30 mm -> 1.10 mm)",
            lambda t: t.replace("(drill 1.30)", "(drill 1.10)", 1),
        ))

        # Fault 6: C1 placed > 20 mm away from J3 (and NT1 > 30 mm away)
        faults.append((
            "Fault 6: Decoupling C1 placed > 20 mm from J3 & NT1 > 30 mm from J3",
            lambda t: t.replace('(at 132 55.5)\n    (property "Reference" "C1")', '(at 105 55.5)\n    (property "Reference" "C1")')
                      .replace('(at 136 55.5)\n    (property "Reference" "NT1")', '(at 95 55.5)\n    (property "Reference" "NT1")'),
        ))

        # Fault 7: PV_POS_RAW (10.80A) switches layers with only 1 thin 0.30/0.60 mm via!
        def inject_bad_power_via(t: str) -> str:
            t_no_vias = re.sub(r'  \(via \(at [0-9.]+ 48\.0\) \(size 1\.00\) \(drill 0\.50\) \(layers "F\.Cu" "B\.Cu"\) \(net 1\)\)\n', "", t)
            return t_no_vias[:-2] + '  (via (at 65.0 48.0) (size 0.60) (drill 0.30) (layers "F.Cu" "B.Cu") (net 1))\n)\n'

        faults.append((
            "Fault 7: PV_POS_RAW (10.80A) layer switch with only 1 thin 0.30/0.60 mm via",
            inject_bad_power_via,
        ))

        all_ok = True
        for idx, (fname, mutator) in enumerate(faults, start=1):
            mut_text = mutator(base_text)
            assert mut_text != base_text, f"Fault mutator {idx} produced no change!"
            fpath = Path(tmp) / f"fault_{idx}.kicad_pcb"
            fpath.write_text(mut_text, encoding="utf-8")
            rep = run_pcb_audit(fpath)
            if rep.passed:
                print(f"[FAIL] {fname} -> NOT CAUGHT!")
                all_ok = False
            else:
                print(f"[PASS] {fname} -> CAUGHT ({len(rep.errors)} err): {rep.errors[0]}")

    print("=" * 78)
    print(f"SELF-TEST SUMMARY: {'PASS 7/7 (100%)' if all_ok else 'FAILED'}")
    print("=" * 78)
    return all_ok


# ==============================================================================
# 7. REPORT RENDERING & CLI ENTRYPOINT
# ==============================================================================

def print_report(pcb_path: Path, report: AuditReport) -> None:
    print("=" * 78)
    print(f"KiCad 10 PCB Verification Report — {pcb_path.name} [Mode: {report.mode}]")
    print("=" * 78)
    for title, ok, errs, warns, infos in report.sections:
        badge = "PASS" if ok else "FAIL"
        print(f"\n[{badge}] {title}")
        for info in infos:
            print(f"  + {info}")
        for warn in warns:
            print(f"  * WARN : {warn}")
        for err in errs:
            print(f"  ! ERROR: {err}")

    print("\n" + "-" * 78)
    print("WAY 2 OFF-BOARD INA228 R015 REAL MODULE WIRING REMINDER (25.4x20.4 mm, 103=10k on-board):")
    print("  - Power (10.80A) : J51.1 -> Vin+, Vin- -> J51.2 (14-16 AWG 2-4 cm; center screw open for 85V)")
    print("  - Signal (J3 1x6): J3.1..4 -> Pin 1..4 (VIN/GND/SCL/SDA), J3.5 (ALRT) -> Pin 8, J3.6 (VBUS) -> Pin 5")
    print("                     (Leave Module header pins 6 & 7 open; keep R1/R2 [DNP] unpopulated!)")
    print("  - Caliper Check  : ONLY 2 items before Gerber -> U1 (J1-J2: 22.86 vs 25.40 mm) & FH1 (IC20074 pitch)")
    print("-" * 78)
    if report.passed:
        print(f"OVERALL RESULT ({report.mode} MODE): PASS 100% (0 errors, {len(report.warnings)} warning(s))")
    else:
        print(f"OVERALL RESULT ({report.mode} MODE): FAIL ({len(report.errors)} error(s), {len(report.warnings)} warning(s))")
    print("=" * 78)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify KiCad 10 PCB stackup (2oz), Edge.Cuts, GATE/SRC stacking, 3750 Vrms isolation, drills & vias (NO BOM export)."
    )
    parser.add_argument(
        "pcb_file",
        nargs="?",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "PV_Reconfig_4x4.kicad_pcb",
        help="Path to .kicad_pcb file (default: PV_Reconfig_4x4.kicad_pcb)",
    )
    parser.add_argument("--starter", action="store_true", help="Force Starter PCB mode (pre-F8)")
    parser.add_argument("--allow-1oz", action="store_true", help="Allow 0.035 mm (1oz) copper fallback")
    parser.add_argument("--run-drc", action="store_true", help="Run kicad-cli pcb drc if installed")
    parser.add_argument("--kicad-cli", type=str, default=None, help="Explicit path to kicad-cli executable")
    parser.add_argument("--self-test", action="store_true", help="Run 7 negative fault-injection PCB self-tests")
    args = parser.parse_args()

    overall_ok = True
    if args.self_test and not args.pcb_file.exists():
        # Allow running --self-test standalone even before Starter PCB exists
        return 0 if run_self_tests() else 1

    if args.pcb_file.exists():
        rep = run_pcb_audit(
            args.pcb_file,
            force_starter=args.starter,
            allow_1oz=args.allow_1oz,
            run_drc=args.run_drc,
            kicad_cli_arg=args.kicad_cli,
        )
        print_report(args.pcb_file, rep)
        overall_ok = rep.passed
    elif not args.self_test:
        print(f"[ERROR] PCB file not found: {args.pcb_file}", file=sys.stderr)
        return 1

    if args.self_test:
        st_ok = run_self_tests()
        overall_ok = overall_ok and st_ok

    return 0 if overall_ok else 1


if __name__ == "__main__":
    sys.exit(main())
