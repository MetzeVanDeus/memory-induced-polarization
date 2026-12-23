"""Section 8 'smallest test' in the original equations: q=l=1, 60/40 -> 99/1.
Usage: python src/timing_ladder.py [deltas...]"""
import sys, os, json, time, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from longrun import timing_kernel
from direct import initial_state
from note_formulas import S_eq6
L0, L1 = np.log(1.5), np.log(99.0)
q, ell = 1.0, 1.0
S0, Spi = S_eq6(1, 1, 0.0), S_eq6(1, 1, np.pi)
I = 2 * np.log(np.sinh(L1 / 2) / np.sinh(L0 / 2))
deltas = [float(a) for a in sys.argv[1:]] or [0.08, 0.04, 0.02, 0.01]
spp = int(os.environ.get("SPP", "50"))
out = []
for dl in deltas:
    row = dict(delta=dl, spp=spp)
    for name, word, S in [("identical", np.array([1.0]), S0), ("alternating", np.array([1.0, -1.0]), Spi)]:
        n0, m0 = initial_state(L0)
        t0 = time.time()
        tf, tb, tl, above, tend, nrm, Lend = timing_kernel(np.concatenate([n0, m0]), q, word, ell, dl, spp, L1, 40.0 / (dl * dl * S0))
        pred = I / (dl * dl * S / 2)
        row[name] = dict(t_first=tf, t_block=tb, t_last_up=tl, stays_above=bool(above), pred=pred,
                         scaled_first=tf * dl * dl, ratio_to_pred=tf / pred, normdrift=nrm, wall=time.time() - t0)
        print(f"d={dl:.4f} {name:11s} t_first={tf:.6e} t_block={tb:.6e} t_last_up={tl:.6e} pred={pred:.6e} first/pred={tf/pred:.6f} "
              f"d^2*t={tf*dl*dl:.4f} above={above} norm={nrm:.1e} [{time.time()-t0:.1f}s]", flush=True)
    row["time_ratio"] = row["identical"]["t_first"] / row["alternating"]["t_first"]
    print(f"   ratio identical/alternating = {row['time_ratio']:.6f}  (limit S(pi)/S(0) = {Spi/S0:.6f})", flush=True)
    out.append(row)
fn = os.path.join(os.path.dirname(__file__), "..", "results", f"timing_spp{spp}_{'_'.join(map(str, deltas))}.json")
json.dump(dict(S0=S0, Spi=Spi, I=I, runs=out), open(fn, "w"), indent=1)
