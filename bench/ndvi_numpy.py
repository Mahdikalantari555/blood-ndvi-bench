#!/usr/bin/env python3
import json
import sys

import numpy as np

red_path = sys.argv[1] if len(sys.argv) > 1 else "data/red.u16le.raw"
nir_path = sys.argv[2] if len(sys.argv) > 2 else "data/nir08.u16le.raw"

red = np.fromfile(red_path, dtype="<u2").astype(np.float64)
nir = np.fromfile(nir_path, dtype="<u2").astype(np.float64)
repeat = int(sys.argv[3]) if len(sys.argv) > 3 else 1
for _ in range(repeat):
    denom = nir + red
    valid = denom > 0
    ndvi = np.empty_like(denom)
    ndvi[valid] = (nir[valid] - red[valid]) / denom[valid]
    vals = ndvi[valid]
print(json.dumps({
    "count": int(red.size),
    "valid": int(valid.sum()),
    "mean": float(vals.mean()),
    "min": float(vals.min()),
    "max": float(vals.max()),
    "sum": float(vals.sum()),
}))
