import base64
import random
import secrets
import json
from pathlib import Path


CHUNK_RANGES = {
    "dns":   (20, 30),
    "icmp":  (300, 600),
    "https": (800, 1200),
}


def _default_sid() -> str:
    """Random 4-hex-char session id, e.g. 'a3f1'."""
    return secrets.token_hex(2)


def _chunk_sizes(data: bytes, channel: str, rng: random.Random) -> list[bytes]:
    """Split data into random-sized chunks within the channel's range."""
    lo, hi = CHUNK_RANGES[channel]
    out, i = [], 0
    while i < len(data):
        size = rng.randint(lo, hi)
        out.append(data[i:i + size])
        i += size
    return out or [b""]

# ── DNS parameters ──             # raw bytes per chunk → 48 base32 chars
DNS_DOMAIN = "exfil.test"    # static suffix (never resolved)


def encode_dns(data: bytes, sid: str | None = None, seed: int | None = None) -> list[str]:
    rng = random.Random(seed)
    sid = sid or _default_sid()
    chunks = _chunk_sizes(data, "dns", rng)
    names = []
    for seq, chunk in enumerate(chunks, start=1):
        b32 = base64.b32encode(chunk).decode("ascii").rstrip("=")
        names.append(f"{seq}.{sid}.v1.{b32}.{DNS_DOMAIN}")
    return names


def decode_dns(names: list[str]) -> bytes:
    """Reverse of encode_dns. Order-independent: sorts by seq label."""
    # 1. Sort so chunks are concatenated in original order
    ordered = sorted(names, key=lambda n: int(n.split(".")[0]))

    # 2. Extract base32 label (index 3), decode, concatenate
    parts = []
    for name in ordered:
        b32 = name.split(".")[3]
        padding = "=" * (-len(b32) % 8)      # re-add stripped padding
        parts.append(base64.b32decode(b32 + padding))
    return b"".join(parts)

# ── ICMP parameters ──


def encode_icmp(data: bytes, sid: str | None = None, seed: int | None = None) -> list[bytes]:
    rng = random.Random(seed)
    sid = sid or _default_sid()
    chunks = _chunk_sizes(data, "icmp", rng)
    total = len(chunks)
    out = []
    for seq, chunk in enumerate(chunks, start=1):
        header = {"v": 1, "sid": sid, "seq": seq, "tot": total}
        header_bytes = json.dumps(header).encode("utf-8")
        b64u = base64.urlsafe_b64encode(chunk).decode("ascii").rstrip("=")
        out.append(header_bytes + b"|" + b64u.encode("ascii"))
    return out


def decode_icmp(chunks: list[bytes]) -> bytes:
    """Reverse of encode_icmp. Order-independent: sorts by header seq."""
    def seq_of(chunk: bytes) -> int:
        header_bytes = chunk.split(b"|", 1)[0]
        return json.loads(header_bytes)["seq"]

    ordered = sorted(chunks, key=seq_of)

    parts = []
    for chunk in ordered:
        _, _, b64u_bytes = chunk.partition(b"|")
        b64u = b64u_bytes.decode("ascii")
        padding = "=" * (-len(b64u) % 4)
        parts.append(base64.urlsafe_b64decode(b64u + padding))
    return b"".join(parts)

# ── HTTPS parameters ──


def encode_https(data: bytes, sid: str | None = None, seed: int | None = None) -> list[dict]:
    rng = random.Random(seed)
    sid = sid or _default_sid()
    chunks = _chunk_sizes(data, "https", rng)
    total = len(chunks)
    return [
        {
            "v": 1,
            "sid": sid,
            "seq": seq,
            "tot": total,
            "data": base64.urlsafe_b64encode(c).decode("ascii").rstrip("="),
        }
        for seq, c in enumerate(chunks, start=1)
    ]


def decode_https(chunks: list[dict]) -> bytes:
    """Reverse of encode_https. Sorts by seq, decodes each data field."""
    parts = []
    for item in sorted(chunks, key=lambda d: d["seq"]):
        b64u = item["data"]
        padding = "=" * (-len(b64u) % 4)
        parts.append(base64.urlsafe_b64decode(b64u + padding))
    return b"".join(parts)
