# Validation

## Verified baseline
- Unit tests: [successful run](https://github.com/kaoutar-2024/Automotive-CAN-Diagnostics/actions/runs/48551308436).
- Browser smoke test and screenshot artifact: [successful run](https://github.com/kaoutar-2024/Automotive-CAN-Diagnostics/actions/runs/48551308532).

## Acceptance criteria
Synthetic records must be reproducible; missing samples and range violations must be reported; normal records must not generate findings. The dashboard must display findings and provide a JSON export.

## Scope
Offline fictional scalar telemetry only. No CAN protocol implementation or real vehicle integration. Visual media and expanded scenarios remain pending.
