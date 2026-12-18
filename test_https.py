import json
from pathlib import Path
from encoder import encode_https, decode_https

for fname in ["synthetic_small.json", "synthetic_small.csv", "synthetic_small.txt"]:
    raw = Path(f"fixtures/{fname}").read_bytes()
    chunks = encode_https(raw, seed=42)
    assert decode_https(chunks) == raw, f"round-trip FAILED for {fname}"

    for c in chunks:
        body = json.dumps(c).encode("utf-8")
        assert json.loads(body) == c

    print(f"{fname:24}  raw={len(raw):5}B  chunks={len(chunks):3}  "
          f"sid={chunks[0]['sid']}  tot={chunks[0]['tot']}")

print("HTTPS JSON-body round-trip OK")
