# Architecture

```mermaid
flowchart LR
 A[Synthetic samples] --> B[Offline analyzer]
 B --> C[Findings]
 A --> D[Streamlit dashboard]
 C --> D
 D --> E[JSON export]
```

The application uses fictional scalar telemetry. It does not connect to vehicles or implement CAN frames. Missing samples and range violations are educational examples.

## Launch

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
