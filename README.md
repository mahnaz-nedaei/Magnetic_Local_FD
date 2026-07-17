# Local Fractal Dimension Calculation for Magnetic Data

## Description

This repository provides a Python implementation of the Local Fractal Dimension (Local FD) algorithm developed for the analysis of ground magnetic data.

The program reproduces the workflow presented in the associated manuscript by:

1. Reading raw magnetic measurements.
2. Counting the frequency of each unique magnetic value.
3. Computing cumulative frequency.
4. Calculating logarithmic values.
5. Computing Local Fractal Dimension using a point-to-point log-log slope.

## Input

Excel file:

```
MagneticData.xlsx
```

Required columns:

| Column | Description |
|---------|-------------|
| X | X coordinate |
| Y | Y coordinate |
| Magnetic | Magnetic field value |

## Output

```
Local_Fractal_Dimension_Results.xlsx
```

Output columns:

- Magnetic
- Count
- Cumulative_Count
- Log_Magnetic
- Log_Cumulative
- Local_FD

## Requirements

Python 3.11 or newer

Install required packages:

```bash
pip install -r requirements.txt
```

## Run

```bash
python magnetic_fd.py
```

## Notes

This repository contains the computational implementation of the Local Fractal Dimension algorithm described in the associated manuscript.

Spatial analyses (e.g., GIS-based clustering and hotspot analysis) are intentionally not included because they are performed using GIS software after the Local FD values have been calculated.