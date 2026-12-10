# IEUK Engineering Project

Wind-turbine telemetry analysis completed during Bright Network Internship Experience UK (Engineering), June 2026. An educational engineering exercise, not a deployed commercial monitoring system.

## Approach

- Load supplied Excel telemetry using Python and pandas.
- Group readings by turbine ID and calculate mean temperature and maximum vibration.
- Flag turbines with mean temperature above 85°C or maximum vibration above 15 mm/s.
- Package the analysis with Docker and propose an event-driven AWS monitoring architecture.

## Findings

| Turbine | Observed value | Threshold |
|---|---:|---:|
| T-04 | Mean temperature 90.6°C | 85°C |
| T-07 | Maximum vibration 25.0 mm/s | 15 mm/s |

## Running locally

Place the original `telemetry_data.xlsx` in the repository root if not already present.

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python Parsing.py
```

## Docker

With the dataset in the repository root:

```sh
docker build -t ieuk-telemetry .
docker run --rm ieuk-telemetry
```

## Proposed architecture

AWS Kinesis for event ingestion, AWS Lambda for processing, and downstream dashboard, alerting and storage services. The CTO report discusses pub-sub, operational overhead and selective retention of failed turbine events. This is a design proposal, not a live AWS deployment.

[Original project artefacts (Google Drive)](https://drive.google.com/drive/folders/1pQJw8Y08hUIQrGbJLPE38JpIRbjCiBKv) (access may require permission).

Original project materials are from the IEUK exercise; repository documentation has been added for portfolio presentation.
