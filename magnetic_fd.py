import pandas as pd
import numpy as np

# ============================================================
# Local Fractal Dimension Calculation for Magnetic Data
# Author: Mahnaz Nedaei
# Input : MagneticData.xlsx
# Output: Local_Fractal_Dimension_Results.xlsx
# ============================================================

INPUT_FILE = "MagneticData.xlsx"
OUTPUT_FILE = "Local_Fractal_Dimension_Results.xlsx"


def main():

    # --------------------------------------------------------
    # Read input data
    # --------------------------------------------------------

    df = pd.read_excel(INPUT_FILE)

    required_columns = ["X", "Y", "Magnetic"]

    for col in required_columns:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    # --------------------------------------------------------
    # Count frequency of each magnetic value
    # (Equivalent to Excel Pivot Table)
    # --------------------------------------------------------

    result = (
        df.groupby("Magnetic")
          .size()
          .reset_index(name="Count")
    )

    # --------------------------------------------------------
    # Sort magnetic values (Descending)
    # --------------------------------------------------------

    result = result.sort_values(
        by="Magnetic",
        ascending=False
    ).reset_index(drop=True)

    # --------------------------------------------------------
    # Cumulative Count
    # --------------------------------------------------------

    result["Cumulative_Count"] = result["Count"].cumsum()

    # --------------------------------------------------------
    # Logarithms
    # --------------------------------------------------------

    result["Log_Magnetic"] = np.log10(result["Magnetic"])

    result["Log_Cumulative"] = np.log10(result["Cumulative_Count"])

    # --------------------------------------------------------
    # Local Fractal Dimension
    # Excel equation:
    # =(H2-H3)/(G2-G3)
    # --------------------------------------------------------

    fd = []

    for i in range(len(result) - 1):

        delta_log_n = (
            result.loc[i, "Log_Cumulative"]
            - result.loc[i + 1, "Log_Cumulative"]
        )

        delta_log_m = (
            result.loc[i, "Log_Magnetic"]
            - result.loc[i + 1, "Log_Magnetic"]
        )

        if abs(delta_log_m) < 1e-12:
            fd.append(np.nan)
        else:
            fd.append(delta_log_n / delta_log_m)

    # Last row has no Local FD
    fd.append(np.nan)

    result["Local_FD"] = fd

    # --------------------------------------------------------
    # Save results
    # --------------------------------------------------------

    result.to_excel(OUTPUT_FILE, index=False)

    print("----------------------------------------")
    print("Calculation completed successfully.")
    print(f"Output saved as: {OUTPUT_FILE}")
    print("----------------------------------------")


if __name__ == "__main__":
    main()