# Discord post draft — #community-projects
# Do not send without explicit approval of this exact text.

Title: NDVI benchmark on a real Sentinel-2 scene (Blood vs Rust vs C vs NumPy)

Hi everyone — I'm a remote sensing / geoinformatics MSc student working with
Sentinel-2 time series. I built Bloodory (a local-first agent memory engine)
in Blood earlier, and now I want to bring Blood into Earth observation.

First step is a small, honest benchmark: NDVI statistics over a real
Sentinel-2 scene (2.16M pixels, red + NIR), same raw band data for everyone.

20 passes in-process, median:
- Blood 0.0.23: 185 ms, 181 KB binary
- C -O3: 198 ms, 17 KB
- Rust -O stripped: 241 ms, 365 KB
- Python/NumPy: 1511 ms

One end-to-end CLI pass: Blood 21.8 ms, C 21.5 ms, Rust 24.3 ms, Python 470 ms.
All four agree on mean NDVI = 0.4497603449.

Caveats up front: raw input (no GeoTIFF decoding yet), single-threaded scalar
loops vs vectorized NumPy, Python time includes interpreter/NumPy import, one
machine and one simple kernel. Not claiming Blood beats Rust in general —
just sharing a real geospatial data point.

Repo: <LINK>

Next I want to build the foundational layer: GeoTIFF/COG windowed reads,
typed Sentinel-2 bands/scenes (nodata, scale/offset, CRS, time), spectral
indices and zonal time-series stats. If anyone here is doing geospatial /
raster / EO work in Blood, I'd love to compare notes and avoid reinventing
what already exists.

Built with help from an AI agent, reviewed and published by me.
