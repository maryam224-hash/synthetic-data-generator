import json
from pathlib import Path
from encoder import encode_icmp, decode_icmp

for fname in ["synthetic_small.json", "synthetic_small.csv", "synthetic_small.txt"]:
    raw = Path(f"fixtures/{fname}").read_bytes()
    chunks = encode_icmp(raw, seed=42)
    assert decode_icmp(chunks) == raw, f"round-trip FAILED for {fname}"

    first_header = json.loads(chunks[0].split(b"|", 1)[0])
    print(f"{fname:24}  raw={len(raw):5}B  chunks={len(chunks):3}  "
          f"sid={first_header['sid']}  tot={first_header['tot']}")

raw = Path("fixtures/synthetic_small.json").read_bytes()
chunks = encode_icmp(raw, seed=42)
assert decode_icmp(list(reversed(chunks))) == raw
print("ICMP reversed-order round-trip OK")
