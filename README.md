# Automotive CAN Diagnostics

Educational, offline simulation of fictional vehicle telemetry. No physical vehicle, CAN interface, real ECU identifiers or diagnostic commands are used.

## Scope
Generate synthetic records, detect missing samples and out-of-range values, and summarize findings. This initial implementation is a telemetry analysis prototype, not a CAN protocol implementation.

## Run
`python simulator.py`

## Test
`python -m unittest discover -s tests`

## Architecture
Synthetic generator → offline analyzer → JSON report.

## Status
Initial implementation; execution and validation pending.
