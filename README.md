# Automotive CAN Diagnostics — Offline Telemetry Lab

An educational prototype for analyzing fictional telemetry records. This repository currently demonstrates generic sample analysis, not CAN protocol communication or ECU diagnostics.

## Features
- Deterministic synthetic sample generator
- Missing sample and range violation detection
- Streamlit dashboard and JSON report export
- Unit tests and GitHub Actions configuration

## Architecture

```mermaid
flowchart LR
 A[Synthetic records] --> B[Offline analyzer]
 B --> C[Dashboard]
 A --> C
 C --> D[JSON report]
```

## Quick start

Requires Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python simulator.py
python -m streamlit run app.py
```

## Testing

```sh
python -m unittest discover -s tests
```

The deterministic example is designed to produce one missing-sample finding and one range violation. See [architecture notes](docs/architecture.md).

## Limitations
No vehicle connection, physical hardware, CAN frames or real ECU identifiers. The dashboard and tests require execution verification. This is an educational software prototype, not an automotive-grade diagnostic product.
