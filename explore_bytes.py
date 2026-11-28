from pathlib import Path

path = Path("fixtures/synthetic_small.json")

# Mode "rb" = read binary
with open(path, "rb") as f:
    data = f.read()

print("type      :", type(data))
print("length    :", len(data))
print("first 60  :", data[:60])
print("last  60  :", data[-60:])
