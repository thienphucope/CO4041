import xml.etree.ElementTree as ET
from pathlib import Path
import re

def parse_sexp(text):
    tokens = re.findall(r'\(|\)|"(?:\\.|[^"\\])*"|[^\s()]+', text)
    stack = [[]]
    for tok in tokens:
        if tok == '(':
            lst = []
            stack[-1].append(lst)
            stack.append(lst)
        elif tok == ')':
            stack.pop()
        else:
            if tok.startswith('"') and tok.endswith('"'):
                tok = tok[1:-1].replace('\\"', '"').replace('\\\\', '\\').replace('\\n', '\n')
            stack[-1].append(tok)
    return stack[0][0]

def find_all(node, tag):
    return [c for c in node if isinstance(c, list) and len(c) > 0 and c[0] == tag]

def find_one(node, tag):
    for c in node:
        if isinstance(c, list) and len(c) > 0 and c[0] == tag:
            return c
    return None

sch = parse_sexp(Path("kicad/PV_Reconfig_4x4.kicad_sch").read_text(encoding="utf-8"))

print("=== TEXT NOTES IN MAIN SCHEMATIC ===")
for t in find_all(sch, "text"):
    print(f"TEXT @ {find_one(t, 'at')}: {t[1]!r}")

print("\n=== LIB SYMBOLS & PINS ===")
lib_syms = find_one(sch, "lib_symbols")
sym_defs = {}
for sym in find_all(lib_syms, "symbol"):
    name = sym[1]
    pins = []
    for sub in find_all(sym, "symbol"):
        for pin in find_all(sub, "pin"):
            ptype = pin[1]
            pstyle = pin[2]
            at = find_one(pin, "at")
            pname = find_one(pin, "name")[1]
            pnum = find_one(pin, "number")[1]
            pins.append((pnum, pname, ptype, float(at[1]), float(at[2])))
    sym_defs[name] = pins
    print(f"\nSymbol {name}:")
    for p in sorted(pins, key=lambda x: (int(x[0]) if x[0].isdigit() else 999, x[0])):
        print(f"  Pin {p[0]:>2}: {p[1]:<20} ({p[2]}) at ({p[3]}, {p[4]})")

print("\n=== NETLIST FROM XML ===")
tree = ET.parse("out/netlist.xml")
root = tree.getroot()
pin_to_net = {}
for net in root.findall("./nets/net"):
    nname = net.get("name")
    nodes = [(x.get("ref"), x.get("pin"), x.get("pinfunction"), x.get("pintype")) for x in net.findall("node")]
    for ref, pin, fn, pt in nodes:
        pin_to_net[(ref, pin)] = nname
    print(f"NET {nname}: " + ", ".join(f"{r}.{p}({fn}/{pt})" for r,p,fn,pt in nodes))

print("\n=== J1 / J2 PIN MAPPING & CONNECTIONS ===")
for ref in ["J1", "J2", "J3", "J50", "J51", "F1", "D50", "C1", "NT1"]:
    comp = root.find(f"./components/comp[@ref='{ref}']")
    if comp is None:
        continue
    val = comp.findtext("value")
    fp = comp.findtext("footprint")
    lib = comp.find("libsource").get("lib")
    part = comp.find("libsource").get("part")
    print(f"\n{ref} ({val}) [{fp}] lib={lib}:{part}:")
    skey = f"{lib}:{part}"
    for pnum, pname, ptype, _, _ in sorted(sym_defs.get(skey, []), key=lambda x: (int(x[0]) if x[0].isdigit() else 999, x[0])):
        n = pin_to_net.get((ref, pnum), "UNCONNECTED")
        print(f"  Pin {pnum:>2} ({pname:<20}, {ptype:<12}) -> {n}")

print("\n=== PWR_FLAG & POWER SYMBOLS INSTANCES ===")
for sym in find_all(sch, "symbol"):
    lib_id = find_one(sym, "lib_id")[1]
    at = find_one(sym, "at")
    ref = [p[2] for p in find_all(sym, "property") if p[1] == "Reference"][0]
    val = [p[2] for p in find_all(sym, "property") if p[1] == "Value"][0]
    if "PWR_FLAG" in lib_id or lib_id.endswith((":3V3", ":GND_LOGIC", ":PV_POS_RAW", ":PV_NEG")):
        print(f"  {ref} ({val}) [{lib_id}] at ({at[1]}, {at[2]})")

print("\n=== NO_CONNECT COUNT ===")
ncs = find_all(sch, "no_connect")
print(f"Total no_connect in main schematic: {len(ncs)}")
for nc in ncs:
    at = find_one(nc, "at")
    print(f"  NC at ({at[1]}, {at[2]})")

print("\n=== SHEETS IN MAIN SCHEMATIC ===")
for sh in find_all(sch, "sheet"):
    props = {p[1]: p[2] for p in find_all(sh, "property")}
    pins = [(p[1], p[2], find_one(p, "at")) for p in find_all(sh, "pin")]
    print(f"Sheet {props.get('Sheetname')} ({props.get('Sheetfile')}): pins={[(a,b) for a,b,_ in pins]}")
