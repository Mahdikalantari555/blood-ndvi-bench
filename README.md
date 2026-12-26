# Blood NDVI benchmark 🩸

**A first Earth-observation data point for Blood.**

This is a deliberately small first step toward Earth-observation tools in
[Blood](https://github.com/anomalyco/blood): one real benchmark, published
with its caveats, before building the foundational layer.

## Benchmark: NDVI on a real Sentinel-2 scene

Scene `sentinel_20200828_39RTQ_7T125007`, red (B4) and NIR (B8),
1466×1471 = 2,156,486 pixels, EPSG:32639, 10 m.

All four implementations read the same raw little-endian uint16 band data
(exported from the GeoTIFFs) and compute NDVI statistics. This measures CLI
startup + file read + compute, not GeoTIFF decoding — that comes next.
NDVI uses DN values directly because the reflectance scale cancels in the
ratio. Pixels with `nir + red == 0` are excluded as invalid.

Median of 15 runs after 3 warmups, one machine:

### One pass, end-to-end CLI

| Implementation | Median | Binary |
|---|---:|---:|
| Blood 0.0.23 (release) | 21.8 ms | 181 KB |
| C (gcc -O3 -march=native) | 21.5 ms | 17 KB |
| Rust 1.101 (rustc -O, stripped) | 24.3 ms | 365 KB |
| Python + NumPy | 470.4 ms | — |

### Twenty passes in-process (compute-heavy)

| Implementation | Median | Per pass |
|---|---:|---:|
| Blood 0.0.23 (release) | 185.0 ms | ~9.3 ms |
| C (gcc -O3 -march=native) | 197.8 ms | ~9.9 ms |
| Rust 1.101 (rustc -O, stripped) | 241.0 ms | ~12.1 ms |
| Python + NumPy | 1511.0 ms | ~75.5 ms |

All four agree: count = valid = 2,156,486, mean NDVI = 0.4497603449,
min = -0.9278846154, max = 0.9991779696.

### Caveats

- Python time includes interpreter and NumPy import — the honest end-to-end
  CLI cost, but not pure compute.
- Blood, C and Rust are single-threaded scalar loops; NumPy is vectorized.
- Raw input, not GeoTIFF/COG decoding.
- One machine, one scene, one simple kernel. This is a starting point for
  discussion, not a claim that Blood is universally faster than Rust or C.
- Rust and C are benchmark references only; the application itself is written in Blood.

## Reproduce

You need the two raw band files in `data/` (`red.u16le.raw`,
`nir08.u16le.raw`; see `data/meta.json` for scene metadata and hashes).
They are exported from the Sentinel-2 GeoTIFFs in
[mahdi555/s2-clear-scenes](https://huggingface.co/datasets/mahdi555/s2-clear-scenes).

```sh
blood test && blood check && blood lint
blood build --release -o ndvi-blood
gcc -O3 -march=native -o ndvi-c bench/ndvi.c
rustc -O -C target-cpu=native -C strip=symbols -o ndvi-rust bench/ndvi.rs
python3 bench/bench.py 1
python3 bench/bench.py 20
```

## Roadmap

1. GeoTIFF/COG windowed reading in Blood
2. Typed Sentinel-2 band/scene model (wavelength, resolution, scale, nodata, CRS, time)
3. Spectral indices with explicit invalid-pixel handling
4. Zonal statistics over polygons and time series
5. STAC search

Built with help from an AI agent, reviewed and published by a human.
Feedback and corrections welcome — especially from anyone doing
geospatial or Earth-observation work in Blood.
