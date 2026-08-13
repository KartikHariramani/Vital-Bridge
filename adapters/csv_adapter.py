# adapters/csv_adapter.py

import pandas as pd
from utils.validation import validate_vitals

COLUMN_MAPPINGS = {
    "HR": ["heart rate", "hr", "pulse", "heartrate", "hr (bpm)"],
    "SpO2": ["oxygen saturation", "spo2", "sp_o2", "saturation", "spo2 (%)"],
    "SBP": ["systolic", "sys", "sbp", "systolic bp", "sbp (mmHg)", "systolic pressure"],
    "DBP": ["diastolic", "dia", "dbp", "diastolic bp", "dbp (mmHg)", "diastolic pressure"],
    "MAP": ["mean arterial pressure", "map", "mean pressure", "map (mmHg)"],
    "EtCO2": ["etco2", "et co2", "et_co2", "etco2 (mmHg)"],
    "RR": ["respiratory rate", "rr", "resp rate", "respiratoryrate", "rr (/min)", "resp. rate"]
}

def detect_column_name(col_name, mapping):
    col_clean = str(col_name).strip().lower()
    for standard_key, list_of_aliases in mapping.items():
        if col_clean in list_of_aliases:
            return standard_key
    return None

def parse_vital_file(file_contents, file_name):
    """
    Parses a CSV or Excel file containing vital signs.
    Standardizes column headers and checks rows.
    """
    if file_name.endswith(".csv"):
        df = pd.read_csv(file_contents)
    elif file_name.endswith((".xlsx", ".xls")):
        df = pd.read_excel(file_contents)
    else:
        raise ValueError("Unsupported file format. Please upload CSV or Excel.")

    # Standardize columns
    new_cols = {}
    for col in df.columns:
        std_col = detect_column_name(col, COLUMN_MAPPINGS)
        if std_col:
            new_cols[col] = std_col

    df = df.rename(columns=new_cols)

    # Check if necessary columns exist
    required = ["HR", "SpO2", "SBP", "DBP", "EtCO2", "RR"]
    missing = [r for r in required if r not in df.columns]
    
    if missing:
        raise ValueError(f"Missing required vital columns in file: {', '.join(missing)}")

    # Ensure MAP is calculated if missing
    if "MAP" not in df.columns:
        df["MAP"] = df["DBP"] + (df["SBP"] - df["DBP"]) / 3.0
    else:
        # Fill missing MAP values
        mask = df["MAP"].isna()
        df.loc[mask, "MAP"] = df.loc[mask, "DBP"] + (df.loc[mask, "SBP"] - df.loc[mask, "DBP"]) / 3.0

    # Ensure Timestamp column is present or create sequential ones
    time_cols = [c for c in df.columns if str(c).lower() in ["timestamp", "time", "date"]]
    if time_cols:
        df = df.rename(columns={time_cols[0]: "Timestamp"})
    else:
        # Generate generic timestamps from now back
        from datetime import datetime, timedelta
        base_time = datetime.now() - timedelta(minutes=len(df))
        df["Timestamp"] = [(base_time + timedelta(minutes=i)).strftime("%H:%M:%S") for i in range(len(df))]

    # Convert values to numeric and clean
    for col in required + ["MAP"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Drop fully empty rows in vitals
    df = df.dropna(subset=required)

    return df
