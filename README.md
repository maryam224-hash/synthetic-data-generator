
# Synthetic Data Generator (Member 4)

A Python-based generator that creates 100% synthetic
test records for isolated academic lab testing.

## Features

- Generates fictional test records using Faker.
- Supports JSON, CSV, and TXT formats.
- Supports three dataset sizes.
- Uses reserved example.test email addresses.
- Does not collect real personal information.

## Requirements

Python 3 and Faker.

## Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install faker
```

## Usage

### Generate JSON

```bash
python3 generate_synthetic_data.py --format json --size small
```

### Generate CSV

```bash
python3 generate_synthetic_data.py --format csv --size medium
```

### Generate TXT

```bash
python3 generate_synthetic_data.py --format txt --size large
```

## Dataset Sizes

| Size | Number of Records |
|---|---:|
| Small | 20 |
| Medium | 100 |
| Large | 500 |

## Custom Record Count

```bash
python3 generate_synthetic_data.py --format json --count 50
```

## Output

Generated files are saved in the data/ directory.

Supported formats:
- JSON
- CSV
- TXT

## Security Note

All records are synthetically generated.
Email addresses use the reserved example.test domain.
Use the generated data only in the approved isolated lab.

## Team Role

Member 4 - Synthetic Data Generator

