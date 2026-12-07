#!/usr/bin/env python3
"""Plan stair geometry from a floor-to-floor rise."""
import argparse, json, math

def calculate(rise, target, going):
    if min(rise, target, going) <= 0:
        raise ValueError("All dimensions must be positive.")
    steps = math.ceil(rise / target)
    actual = rise / steps
    run = steps * going
    return {"steps": steps, "riser_m": actual, "total_run_m": run,
            "slope_degrees": math.degrees(math.atan2(rise, run))}

def main():
    p=argparse.ArgumentParser(description="Stair geometry estimator")
    p.add_argument("--rise",type=float,default=3.0)
    p.add_argument("--target",type=float,default=.18)
    p.add_argument("--going",type=float,default=.28)
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    try:
        if a.self_test:
            assert calculate(3,.18,.28)["steps"] == 17
            print("Self-test passed."); return
        print(json.dumps(calculate(a.rise,a.target,a.going),indent=2))
    except ValueError as e: p.error(str(e))
if __name__=="__main__": main()
