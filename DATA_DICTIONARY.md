# Data Dictionary

## Dataset Overview

- Dataset: AI4I 2020 Predictive Maintenance Dataset
- File: ai4i2020.csv
- Total records: 10,000
- Total columns: 14
- Missing values: 0
- Target variable: Machine failure
- Problem type: Binary classification

## Dataset Features

| Column | Data Type | Unit | Description |
|---|---|---|---|
| UDI | Integer | N/A | Unique record identifier |
| Product ID | String | N/A | Unique product identifier |
| Type | Categorical | N/A | Product quality type: L, M or H |
| Air temperature [K] | Float | Kelvin | Ambient air temperature |
| Process temperature [K] | Float | Kelvin | Machine process temperature |
| Rotational speed [rpm] | Integer | RPM | Machine rotational speed |
| Torque [Nm] | Float | Newton-meter | Rotational force applied |
| Tool wear [min] | Integer | Minutes | Accumulated tool wear |
| Machine failure | Binary | 0 or 1 | Indicates whether machine failure occurred |
| TWF | Binary | 0 or 1 | Tool wear failure |
| HDF | Binary | 0 or 1 | Heat dissipation failure |
| PWF | Binary | 0 or 1 | Power failure |
| OSF | Binary | 0 or 1 | Overstrain failure |
| RNF | Binary | 0 or 1 | Random failure |

## Model Input Features

The predictive maintenance model uses six input features:

1. Type
2. Air temperature [K]
3. Process temperature [K]
4. Rotational speed [rpm]
5. Torque [Nm]
6. Tool wear [min]

## Target Variable

- 0: No machine failure
- 1: Machine failure

## Excluded Features

UDI and Product ID are excluded because they are identifiers.

TWF, HDF, PWF, OSF and RNF are excluded from the model inputs to prevent target leakage.

## Dataset Source

UCI Machine Learning Repository:
https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset
