#!/usr/bin/env python3
"""
Synthetic Data Generator — Member 4 role
-----------------------------------------
Generates 100% fake, synthetic test data for the team's lab-only
exfiltration-channel testing project (DNS / ICMP / HTTPS channels).

IMPORTANT:
- Everything generated here is FAKE data from the `faker` library.
- No real personal information, no real credentials, no real company
  data is ever used or produced by this script.
- Output is meant only to be handed off to the DNS/ICMP/HTTPS channel
  authors (team members 1, 2, 3) as test payloads inside your isolated
  lab environment.

Usage:
    python3 generate_synthetic_data.py --format json --size small --out data/
    python3 generate_synthetic_data.py --format csv --size medium --out data/
    python3 generate_synthetic_data.py --format txt --size large --out data/
"""

import argparse
import csv
import json
import os
import random
import string
from datetime import datetime, timezone

from faker import Faker

fake = Faker()

# Rough payload sizes each channel team might want to test with.
SIZE_PRESETS = {
    "small": 64,       # bytes, e.g. good for DNS label-sized chunks
    "medium": 1024,    # 1 KB, good for a single HTTPS beacon body
    "large": 65536,    # 64 KB, good for bulk/volume testing
}


def random_fake_blob(num_bytes: int) -> str:
    """Build a block of clearly-fake text of roughly num_bytes length."""
    chunks = []
    total = 0
    while total < num_bytes:
        piece = fake.sentence(nb_words=8)
        chunks.append(piece)
        total += len(piece)
    text = " ".join(chunks)
    return text[:num_bytes]


def generate_record() -> dict:
    """One fake 'record' — looks like typical test payload data."""
    return {
        "id": fake.uuid4(),
        "fake_name": fake.name(),
        "fake_email": fake.free_email(),
        "fake_note": fake.sentence(nb_words=12),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "tag": "SYNTHETIC-TEST-DATA-ONLY",
    }



def write_txt(records, out_path):
    with open(out_path, "w") as f:
        for record in records:
            for key, value in record.items():
                f.write(f"{key}: {value}\n")
            f.write("-" * 50 + "\n")

def write_csv(records, out_path):
    if not records:
        return
    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)

def main():
    parser = argparse.ArgumentParser(description="Generate synthetic test data for the lab project.")
    parser.add_argument("--format", choices=["json", "csv", "txt"], default="json",
                         help="Output format for the handoff file.")
    parser.add_argument("--size", choices=["small", "medium", "large"], default="small",
                         help="Approximate payload size preset.")
    parser.add_argument("--count", type=int, default=20,
                         help="Number of fake records to generate (json/csv only).")
    parser.add_argument("--out", default="data", help="Output directory.")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    target_bytes = SIZE_PRESETS[args.size]

    if args.format == "json":
        records = [generate_record() for _ in range(args.count)]
        out_path = os.path.join(args.out, f"synthetic_{args.size}.json")
        write_json(records, out_path)

    elif args.format == "csv":
        records = [generate_record() for _ in range(args.count)]
        out_path = os.path.join(args.out, f"synthetic_{args.size}.csv")
        write_csv(records, out_path)

    else:  # txt
        records = [generate_record() for _ in range(args.count)]
        out_path = os.path.join(args.out, f"synthetic_{args.size}.txt")
        write_txt(records, out_path)

    print(f"[+] Generated synthetic ({args.format}, {args.size}) -> {out_path}")
    print("[+] Reminder: this file contains ONLY fake data. Safe to hand off to channel teams.")

if __name__ == "__main__":
    main()
