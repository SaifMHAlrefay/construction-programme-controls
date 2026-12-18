"""Critical path method: early/late dates, total float and critical path from a CSV (finish-to-start links)."""
import argparse, csv, io

EXAMPLE = """id,name,duration,predecessors
A,Mobilise,5,
B,Excavation,10,A
C,Foundations,15,B
D,Order steel,20,A
E,Erect steel,12,C;D
F,Roof,8,E
G,Services rough-in,10,E
H,Finishes,14,F;G
"""


def cpm(rows):
    acts = {r["id"]: dict(name=r["name"], d=float(r["duration"]),
                          pred=[p for p in (r.get("predecessors") or "").replace(",", ";").split(";") if p.strip()])
            for r in rows}
    for a in acts.values():
        a["pred"] = [p.strip() for p in a["pred"]]
        for p in a["pred"]:
            if p not in acts:
                raise SystemExit(f"unknown predecessor {p}")
    order, seen, temp = [], set(), set()

    def visit(k):
        if k in seen: return
        if k in temp: raise SystemExit(f"logic loop at {k}")
        temp.add(k)
        for p in acts[k]["pred"]: visit(p)
        temp.discard(k); seen.add(k); order.append(k)
    for k in acts: visit(k)
    for k in order:
        a = acts[k]; a["ES"] = max((acts[p]["EF"] for p in a["pred"]), default=0.0); a["EF"] = a["ES"] + a["d"]
    end = max(a["EF"] for a in acts.values())
    succ = {k: [j for j in acts if k in acts[j]["pred"]] for k in acts}
    for k in reversed(order):
        a = acts[k]; a["LF"] = min((acts[s]["LS"] for s in succ[k]), default=end); a["LS"] = a["LF"] - a["d"]
        a["TF"] = a["LS"] - a["ES"]
        a["FF"] = min((acts[s]["ES"] for s in succ[k]), default=end) - a["EF"]
    return acts, order, end


def main():
    ap = argparse.ArgumentParser(description=__doc__ + "\nCSV columns: id,name,duration,predecessors (semicolon-separated).")
    ap.add_argument("csv", nargs="?")
    ap.add_argument("--example", action="store_true", help="print an example CSV")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.example:
        print(EXAMPLE); return
    if a.selftest:
        acts, order, end = cpm(list(csv.DictReader(io.StringIO(EXAMPLE))))
        crit = [k for k in order if abs(acts[k]["TF"]) < 1e-9]
        assert end == 66 and crit == ["A", "B", "C", "E", "G", "H"] and acts["D"]["TF"] == 5 and acts["F"]["TF"] == 2
        print("selftest ok: duration 66 days, critical path A-B-C-E-G-H"); return
    if not a.csv:
        ap.error("give a CSV, --example or --selftest")
    acts, order, end = cpm(list(csv.DictReader(open(a.csv, encoding="utf-8"))))
    print(f"{'ID':6}{'Name':28}{'Dur':>6}{'ES':>7}{'EF':>7}{'LS':>7}{'LF':>7}{'TF':>6}{'FF':>6}")
    for k in order:
        x = acts[k]
        print(f"{k:6}{x['name'][:27]:28}{x['d']:6g}{x['ES']:7g}{x['EF']:7g}{x['LS']:7g}{x['LF']:7g}{x['TF']:6g}{x['FF']:6g}")
    print(f"Project duration: {end:g} (working days). Critical path: {' - '.join(k for k in order if abs(acts[k]['TF'])<1e-9)}")


if __name__ == "__main__":
    main()
