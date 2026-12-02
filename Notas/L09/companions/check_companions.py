"""Check the two Lecture 9 companions against independent Python implementations.

For each page: extract the `// MODEL:BEGIN ... // MODEL:END` block, run it under Node at the
default, all-low and all-high control vectors (plus landmark presets), and compare every read-out
with Python; sweep each control end to end (others at default) and require the read-outs to change
and stay finite; syntax-check the page's whole script. Pattern from Notas/L08/companions.

Run:  python Notas/L09/companions/check_companions.py   (needs `node` on PATH). Exits non-zero
on the first mismatch and prints the verification table otherwise.
"""
import json
import math
import re
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def page_script(name):
    return re.search(r"<script>(.*?)</script>", (HERE / name).read_text(encoding="utf-8"), re.S).group(1)


def run_node(name, body):
    """Run the page's model block followed by `body` (JS that prints JSON); return parsed JSON."""
    model = re.search(r"// MODEL:BEGIN.*?// MODEL:END", page_script(name), re.S).group(0)
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
        f.write(model + "\n" + body)
    return json.loads(subprocess.run(["node", f.name], capture_output=True, text=True, check=True).stdout)


def syntax_check(name):
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
        f.write(page_script(name))
    subprocess.run(["node", "--check", f.name], check=True)


def close(a, b, tol=1e-9):
    if a is None or b is None:
        return a is None and b is None
    if isinstance(a, (bool, str)) or isinstance(b, (bool, str)):
        return a == b
    if isinstance(a, list):
        return len(a) == len(b) and all(close(x, y) for x, y in zip(a, b))
    return math.isclose(float(a), float(b), rel_tol=tol, abs_tol=tol)


def finite(o):
    if isinstance(o, float):
        return math.isfinite(o)
    if isinstance(o, dict):
        return all(finite(v) for v in o.values())
    if isinstance(o, list):
        return all(finite(v) for v in o)
    return True


def eval_vectors(name, vecs, js_fn):
    js = ",".join(f"{json.dumps(k)}:{js_fn}({json.dumps(v)})" for k, v in vecs.items())
    return run_node(name, f"console.log(JSON.stringify({{{js}}}));")


def sweep(name, defaults, ranges, js_fn):
    """Each control at both ends (others at default): finite read-outs, and the control is live."""
    vecs = {"default": defaults}
    for k, (lo, hi) in ranges.items():
        vecs[f"{k}=lo"] = dict(defaults, **{k: lo})
        vecs[f"{k}=hi"] = dict(defaults, **{k: hi})
    res = eval_vectors(name, vecs, js_fn)
    for k, r in res.items():
        assert finite(r), (name, k, r)
    for k in ranges:
        assert res[f"{k}=lo"] != res["default"] or res[f"{k}=hi"] != res["default"], (name, k, "dead control")


# ---------------------------------------------------------------- screening (slides frames 25-32)
def screening_py(tL, tH, aH, k):
    """Independent closed forms for the two-type menu with c = k q^2/2."""
    if not tH > tL:
        return {"ordered": False}
    aL, d = 1 - aH, tH - tL
    qH = tH / k
    qL = max(0.0, (tL - aH / aL * d) / k)
    pL, pH = tL * qL, tH * qH - d * qL
    c = lambda q: k * q * q / 2
    full = aH * tH ** 2 / (2 * k) + aL * tL ** 2 / (2 * k)
    surplus = aH * (tH * qH - c(qH)) + aL * (tL * qL - c(qL))
    a_star = tL / tH
    return dict(ordered=True, qL=qL, pL=pL, qH=qH, pH=pH, rent=d * qL,
                profit=aH * (pH - c(qH)) + aL * (pL - c(qL)), full=full, surplus=surplus,
                dwl=full - surplus, expRent=aH * d * qL, excluded=qL == 0, aStar=a_star,
                side="at" if abs(aH - a_star) < 1e-9 else ("below" if aH < a_star else "above"),
                slackIRH=tH * qH - pH, slackICL=d * (qH - qL),
                qLfi=tL / k, pLfi=tL ** 2 / k, qHfi=qH, pHfi=tH ** 2 / k, mimicFI=d * tL / k)


def check_screening():
    name = "companion-screening-menu.html"
    D = dict(tL=1, tH=2, aH=0.25, k=1)
    ranges = dict(tL=(0.5, 1.9), tH=(1.1, 4), aH=(0.01, 0.99), k=(0.5, 3))
    vecs = {"default": D,
            "low end": dict(tL=0.5, tH=0.6, aH=0.01, k=0.5),
            "high end": dict(tL=3, tH=4, aH=0.99, k=3),
            "landmark aH = 1/2": dict(D, aH=0.5),
            "aH = 0.49": dict(D, aH=0.49),
            "unordered": dict(D, tL=2, tH=2)}
    js = eval_vectors(name, vecs, "model")
    rows = []
    for key, v in vecs.items():
        py, pg = screening_py(**v), js[key]
        for f, val in py.items():
            assert close(val, pg[f]), (key, f, val, pg[f])
        rows.append((key, v, {x: round(py[x], 4) if isinstance(py.get(x), float) else py.get(x)
                              for x in ("qL", "pH", "rent", "profit", "full", "side")}))
    d = js["default"]                                       # the unit's worked case (note 08 section 5)
    assert close(d["qL"], 2 / 3) and close(d["pH"], 10 / 3) and close(d["rent"], 2 / 3)
    assert close(d["profit"], 2 / 3) and close(d["full"], 7 / 8) and close(d["dwl"], 1 / 24)
    assert close(d["mimicFI"], 1)                           # H gains 1 from (1, 1): slides frame 27
    lm = js["landmark aH = 1/2"]
    assert lm["side"] == "at" and lm["excluded"] and close(lm["pH"], 4) and close(lm["profit"], 1)
    assert not js["aH = 0.49"]["excluded"] and js["aH = 0.49"]["side"] == "below"
    assert js["unordered"] == {"ordered": False}
    sweep(name, D, ranges, "model")
    syntax_check(name)
    return rows


# ---------------------------------------------------------------- pivot (Tadelis pp. 297-298)
def clarke_py(rep):
    s = sum(rep)
    build = s >= 0
    m, piv = [], []
    for r in rep:
        o = s - r
        wo = o >= 0
        m.append((o if build else 0) - (o if wo else 0))
        piv.append(build != wo)
    return build, m, piv


def pivot_py(t1, t2, t3, r1):
    build, m, piv = clarke_py([r1, t2, t3])
    pay1 = lambda r: (t1 if clarke_py([r, t2, t3])[0] else 0) + clarke_py([r, t2, t3])[1][0]
    vals = [t1, t2, t3]
    return dict(build=build, m=m, piv=piv, payoffs=[(v if build else 0) + m[i] for i, v in enumerate(vals)],
                pay=pay1(r1), truthPay=pay1(t1), gain=pay1(r1) - pay1(t1), pivot=-(t2 + t3),
                budget=-sum(m), efficient=build == (t1 + t2 + t3 >= 0))


def check_pivot():
    name = "companion-pivot-mechanism.html"
    D = dict(t1=6, t2=-3, t3=-2, r1=6)
    ranges = dict(t1=(-10, 10), t2=(-10, 10), t3=(-10, 10), r1=(-10, 10))
    vecs = {"default": D,
            "low end": dict(t1=-10, t2=-10, t3=-10, r1=-10),
            "high end": dict(t1=10, t2=10, t3=10, r1=10),
            "landmark r1 = pivot": dict(D, r1=5),
            "understate r1 = 4": dict(D, r1=4),
            "harmful exaggeration": dict(t1=-1, t2=3, t3=-4, r1=8)}
    js = eval_vectors(name, vecs, "model")
    rows = []
    for key, v in vecs.items():
        py, pg = pivot_py(**v), js[key]
        for f, val in py.items():
            assert close(val, pg[f]), (key, f, val, pg[f])
        assert pg["gain"] <= 1e-12                                   # Prop. 14.3
        rows.append((key, v, {x: py[x] for x in ("build", "m", "pay", "gain", "budget")}))
    d = js["default"]                                                # note 06 section 5.2
    assert d["build"] and d["m"] == [-5, 0, 0] and d["payoffs"] == [1, -3, -2] and d["budget"] == 5
    assert js["landmark r1 = pivot"]["gain"] == 0 and js["understate r1 = 4"]["gain"] == -1
    assert js["harmful exaggeration"]["gain"] < 0                    # building costs player 1
    # dominance on the whole report grid for many value profiles
    grid = [x / 2 for x in range(-20, 21)]
    probe = run_node(name, "var out=[];[[6,-3,-2],[-1,3,-4],[2.5,-7,4],[0,0,0],[-6,5,0.5]].forEach(function(t){"
                           "var s={t1:t[0],t2:t[1],t3:t[2]};var best=-1e9;" + "".join([]) +
                           f"{json.dumps(grid)}.forEach(function(r){{best=Math.max(best,payoff1(s,r));}});"
                           "out.push([best,payoff1(s,s.t1)]);});console.log(JSON.stringify(out));")
    assert all(close(b, t) for b, t in probe)
    sweep(name, D, ranges, "model")
    syntax_check(name)
    return rows


if __name__ == "__main__":
    for title, rows in [("Screening menu", check_screening()), ("Pivotal tax", check_pivot())]:
        print(f"== {title}: Python == page at every vector")
        for k, v, out in rows:
            print(f"  {k:22s} {v}\n  {'':22s} -> {out}")
    print("All companion checks passed.")
