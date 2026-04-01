# Ooba Home Loans API

A Python wrapper for the Ooba Home Loans calculator endpoints. This library provides simple functions to calculate bond repayments, affordability, transfer costs, extra payments, deposit savings, and amortisation schedules.

## Project Structure

```
oobahomeloans-api/
├── utils/
│   ├── __init__.py
│   └── calculator_endpoints.py
├── main.py
├── pyproject.toml
├── .python-version
├── .gitignore
└── README.md
```

## Requirements

- Python >= 3.14
- [uv](https://github.com/astral-sh/uv) package manager

## Dependencies

| Package | Version | Type |
|---|---|---|
| `requests` | >=2.33.1 | Runtime |

> `requests` is a third-party package and is not built into Python. It is installed automatically via `uv sync`.
> `datetime`, `json`, and `time` are part of the Python standard library and require no installation.

## Installation

```bash
git clone https://github.com/gordoncooks/oobahomeloans-api.git
cd oobahomeloans-api
uv sync
```

## Usage

```python
from utils.calculator_endpoints import *

result = BondRepaymentCalculator(2500000, 1300000, 5, 10.6)
print(result)
```

## Available Functions

| Function | Description |
|---|---|
| `BondAffordabilityCalculator` | Calculate the home loan you qualify for |
| `BondRepaymentCalculator` | Calculate total monthly bond repayments |
| `TransferCostCalculator` | Calculate bond registration and transfer costs |
| `ExtraPaymentsCalculator` | Calculate savings from extra bond payments |
| `DepositSavingsCalculator` | Calculate how much to save for a deposit |
| `AmortisationCalculator` | Calculate interest vs principal breakdown per month |

See [DOCUMENTATION.md](DOCUMENTATION.md) for full details on each function.

## Running

```bash
uv run main.py
```

## Notes

- All functions are decorated with `@timer_dec` which prints the execution time of each call to the console
- All functions return a dictionary by default
- All functions validate inputs and raise a `ValueError` for invalid data
- Dates must be in `YYYY-MM-DD` format with zero-padded months and days