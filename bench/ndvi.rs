use std::env;
use std::fs;

fn main() {
    let args: Vec<String> = env::args().collect();
    let red_path = args.get(1).map(String::as_str).unwrap_or("data/red.u16le.raw");
    let nir_path = args.get(2).map(String::as_str).unwrap_or("data/nir08.u16le.raw");
    let repeat: u64 = args.get(3).and_then(|s| s.parse().ok()).unwrap_or(1);

    let red = fs::read(red_path).expect("read red band");
    let nir = fs::read(nir_path).expect("read nir band");
    let count = (red.len() / 2).min(nir.len() / 2);

    let (mut valid, mut sum, mut min, mut max) = (0u64, 0.0f64, 1.0f64, -1.0f64);
    for _ in 0..repeat {
        valid = 0;
        sum = 0.0;
        min = 1.0;
        max = -1.0;
        for (rb, nb) in red.chunks_exact(2).zip(nir.chunks_exact(2)).take(count) {
            let r = u16::from_le_bytes([rb[0], rb[1]]) as f64;
            let n = u16::from_le_bytes([nb[0], nb[1]]) as f64;
            let denom = n + r;
            if denom > 0.0 {
                let v = (n - r) / denom;
                valid += 1;
                sum += v;
                if v < min { min = v; }
                if v > max { max = v; }
            }
        }
    }
    let mean = if valid > 0 { sum / valid as f64 } else { 0.0 };
    println!("{{\"count\":{count},\"valid\":{valid},\"mean\":{mean:.17},\"min\":{min:.17},\"max\":{max:.17},\"sum\":{sum:.17}}}");
}
