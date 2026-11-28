# Part 5 — Payload Encoding

Encodes Part 4's synthetic data file into channel-safe chunks for
DNS, ICMP, and HTTPS exfiltration, and decodes it back losslessly.

## Files

| File | Purpose |
|---|---|
| encoder.py | 3 encode + 3 decode functions |
| encoding_spec.md | Design decisions and parameters |
| overhead_report.md | Measured sizes and packet counts |
| test_dns.py / test_icmp.py / test_https.py | Round-trip tests |
| fixtures/ | Part 4 output, fixed as test inputs (see fixtures/README.md) |

## Interface (for Parts 1–3 and Part 7)

```python
from encoder import (
    encode_dns, decode_dns,
    encode_icmp, decode_icmp,
    encode_https, decode_https,
)

raw = open("fixtures/synthetic_small.json", "rb").read()

# DNS: list[str], one FQDN per chunk
names = encode_dns(raw)
assert decode_dns(names) == raw

# ICMP: list[bytes], one payload per chunk
payloads = encode_icmp(raw)
assert decode_icmp(payloads) == raw

# HTTPS: list[dict], one JSON body per chunk
bodies = encode_https(raw)
assert decode_https(bodies) == raw