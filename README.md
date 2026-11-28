# Synthetic Data Generator (Member 4)

Generates 100% fake, synthetic test data — no real personal
information, no real credentials, no real company data — for the
channel team (DNS / ICMP / HTTPS) to use in performance and
traffic-signature testing, strictly inside the isolated lab
environment.

## Requirements

```bash
python3 -m venv venv
source venv/bin/activate
pip install faker
```

## Usage

```bash
# JSON file with 20 fake records, small size
python3 generate_synthetic_data.py --format json --size small --count 20 --out data/

# Medium-sized CSV file
python3 generate_synthetic_data.py --format csv --size medium --count 50 --out data/

# Large text blob (useful for volume/throughput testing)
python3 generate_synthetic_data.py --format txt --size large --out data/
```

## Options

| Option | Values | Description |
|---|---|---|
| `--format` | json / csv / txt | Output file format |
| `--size` | small / medium / large | ~64B / ~1KB / ~64KB |
| `--count` | number | Number of records (json/csv only) |
| `--out` | path | Output directory |

## Handoff

Generated files land in the `data/` folder and are handed off directly to:
- **DNS / ICMP / HTTPS channel authors** (Members 1, 2, 3) to use as test payloads
- **Payload Encoding author** (Member 5) afterward, for encoding
- **Traffic Analysis & Documentation** (Member 6), to document the traffic signature

## Security note

All data here is fully generated via the `faker` library and contains
no real information whatsoever. Use is restricted to the isolated lab
environment, after the supervisor has signed off on the project's scope
