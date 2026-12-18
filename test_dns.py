from pathlib import Path
from encoder import encode_dns, decode_dns

for fname in ["synthetic_small.json", "synthetic_small.csv", "synthetic_small.txt"]:
    raw = Path(f"fixtures/{fname}").read_bytes()
    names = encode_dns(raw, seed=42)

    recovered = decode_dns(names)
    assert recovered == raw, f"round-trip FAILED for {fname}"

    for n in names:
        for label in n.split("."):
            assert len(label) <= 63, f"label too long: {label}"

    sizes = sorted({len(n.split(".")[3]) for n in names})
    print(f"{fname:24}  raw={len(raw):5}B  queries={len(names):3}  "
          f"unique-label-lens={len(sizes)}")

print("DNS round-trip OK with variable chunk sizes")
