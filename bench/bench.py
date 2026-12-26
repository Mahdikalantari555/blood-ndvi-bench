#!/usr/bin/env python3
import json
import os
import statistics
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable

REPEAT = sys.argv[1] if len(sys.argv) > 1 else "1"
COMMANDS = {
    "blood": ["../ndvi-blood", "../data/red.u16le.raw", "../data/nir08.u16le.raw", REPEAT],
    "c": ["../ndvi-c", "../data/red.u16le.raw", "../data/nir08.u16le.raw", REPEAT],
    "rust": ["../ndvi-rust", "../data/red.u16le.raw", "../data/nir08.u16le.raw", REPEAT],
    "python_numpy": [PY, "ndvi_numpy.py", "../data/red.u16le.raw", "../data/nir08.u16le.raw", REPEAT],
}


def run(cmd):
    t0 = time.perf_counter()
    out = subprocess.run(cmd, cwd=HERE, capture_output=True, text=True, check=True)
    return time.perf_counter() - t0, json.loads(out.stdout)


results = {}
for name, cmd in COMMANDS.items():
    for _ in range(3):
        run(cmd)
    times, output = [], None
    for _ in range(15):
        dt, output = run(cmd)
        times.append(dt)
    results[name] = {
        "median_s": statistics.median(times),
        "min_s": min(times),
        "mean_s": statistics.mean(times),
        "runs": len(times),
        "output": output,
    }
    print(name, f"median={results[name]['median_s']*1000:.2f}ms",
          f"min={results[name]['min_s']*1000:.2f}ms", output)

with open(os.path.join(HERE, f"results-repeat{REPEAT}.json"), "w") as f:
    json.dump(results, f, indent=2)
