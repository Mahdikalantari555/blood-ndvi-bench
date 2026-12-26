#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static uint16_t *read_all(const char *path, long *out_n) {
    FILE *f = fopen(path, "rb");
    if (!f) { perror(path); exit(1); }
    fseek(f, 0, SEEK_END);
    long bytes = ftell(f);
    fseek(f, 0, SEEK_SET);
    uint16_t *buf = malloc(bytes);
    if (!buf || fread(buf, 1, bytes, f) != (size_t)bytes) { exit(1); }
    fclose(f);
    *out_n = bytes / 2;
    return buf;
}

int main(int argc, char **argv) {
    const char *red_path = argc > 1 ? argv[1] : "data/red.u16le.raw";
    const char *nir_path = argc > 2 ? argv[2] : "data/nir08.u16le.raw";
    long n_red, n_nir;
    uint16_t *red = read_all(red_path, &n_red);
    uint16_t *nir = read_all(nir_path, &n_nir);
    long count = n_red < n_nir ? n_red : n_nir;
    long repeat = argc > 3 ? atol(argv[3]) : 1;
    long valid = 0;
    double sum = 0.0, min = 1.0, max = -1.0;
    for (long rep = 0; rep < repeat; rep++) {
    valid = 0; sum = 0.0; min = 1.0; max = -1.0;
    for (long i = 0; i < count; i++) {
        double r = red[i], n = nir[i], denom = n + r;
        if (denom > 0.0) {
            double v = (n - r) / denom;
            valid++;
            sum += v;
            if (v < min) min = v;
            if (v > max) max = v;
        }
    }
    }
    printf("{\"count\":%ld,\"valid\":%ld,\"mean\":%.17g,\"min\":%.17g,\"max\":%.17g,\"sum\":%.17g}\n",
           count, valid, valid ? sum / valid : 0.0, min, max, sum);
    free(red);
    free(nir);
    return 0;
}
