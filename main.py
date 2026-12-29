import json, os, random


def gen(c):
    cps = c["clicks_per_second"]
    dur = c["duration_seconds"]
    r = c["rhythm"]
    v = c.get("variability") or 0
    T = 1000.0 / cps
    n = int(cps * dur)
    rng = random.Random(c["seed"])
    if r == "steady" or v == 0:
        gaps = [T] * (n - 1)
    elif r == "jittered":
        k = v * 3 ** 0.5
        gaps = [T * (1 + k * (2 * rng.random() - 1)) for _ in range(n - 1)]
        f = (n - 1) * T / sum(gaps)
        gaps = [g * f for g in gaps]
    else:
        lengths = []
        rem = n
        while rem > 20:
            b = rng.randint(3, min(20, rem - 3))
            lengths.append(b)
            rem -= b
        lengths.append(rem)
        k = v * 3 ** 0.5
        q = 0.5
        gaps = []
        for j, b in enumerate(lengths):
            for _ in range(b - 1):
                gaps.append(T * q * (1 + k * (2 * rng.random() - 1)))
            if j < len(lengths) - 1:
                gaps.append(T * (b - (b - 1) * q))
        f = (n - 1) * T / sum(gaps)
        gaps = [g * f for g in gaps]
    out = ["click_index,timestamp_ms", "1,0"]
    t = 0.0
    for i, g in enumerate(gaps):
        t += g
        out.append(f"{i + 2},{t!r}")
    return "\n".join(out) + "\n"


def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(ind)[0]
    with open(os.path.join(ind, name)) as fh:
        lines = [l for l in fh.read().split("\n") if l.strip()]
    res = [gen(json.loads(line)) for line in lines]
    with open(os.path.join(outd, name[:-3] + ".out"), "w") as fh:
        fh.write("".join(res))


main()
