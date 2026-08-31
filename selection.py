import pandas as pd
import numpy as np
import os

WEIGHTS = {
    'CGPA': 0.20,
    'Aptitude Score': 0.20,
    'Technical Test Score': 0.25,
    'Coding Score': 0.25,
    'Communication Score': 0.10
}
CGPA_MIN = 7.0
ATTENDANCE_MIN = 75.0
SELECTION_CUTOFF = 70.0

REQUIRED_COLUMNS = [
    'Student ID', 'Student Name', 'CGPA', 'Aptitude Score',
    'Technical Test Score', 'Coding Score', 'Communication Score',
    'Number of Projects', 'Internship Experience', 'Attendance'
]

def load_data(filepath):
    try:
        df = pd.read_csv(filepath)
    except FileNotFoundError:
        print(f"Error: File not found at {filepath}")
        raise
    except pd.errors.EmptyDataError:
        print("Error: The CSV file is empty.")
        raise
    return df

def clean_data(df):
    missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing columns in CSV: {missing_cols}")

    initial_rows = len(df)
    dropped_info = []

    df = df.dropna(subset=['Student ID', 'Student Name']).copy()
    dropped_missing_info = initial_rows - len(df)
    if dropped_missing_info > 0:
        dropped_info.append(f"{dropped_missing_info} rows dropped due to missing Student ID or Name.")
        initial_rows = len(df)

    numeric_cols = [
        'CGPA', 'Aptitude Score', 'Technical Test Score',
        'Coding Score', 'Communication Score', 'Number of Projects',
        'Internship Experience', 'Attendance'
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    required_numeric = [
        'CGPA', 'Aptitude Score', 'Technical Test Score',
        'Coding Score', 'Communication Score', 'Attendance'
    ]
    df = df.dropna(subset=required_numeric).copy()
    dropped_missing_numeric = initial_rows - len(df)
    if dropped_missing_numeric > 0:
        dropped_info.append(f"{dropped_missing_numeric} rows dropped due to missing numeric values.")
        initial_rows = len(df)

    invalid_conditions = (
        (df['CGPA'] < 0) | (df['CGPA'] > 10) |
        (df['Aptitude Score'] < 0) | (df['Aptitude Score'] > 100) |
        (df['Technical Test Score'] < 0) | (df['Technical Test Score'] > 100) |
        (df['Coding Score'] < 0) | (df['Coding Score'] > 100) |
        (df['Communication Score'] < 0) | (df['Communication Score'] > 100) |
        (df['Attendance'] < 0) | (df['Attendance'] > 100) |
        (df['Number of Projects'] < 0)
    )
    df = df[~invalid_conditions].copy()
    dropped_invalid = initial_rows - len(df)
    if dropped_invalid > 0:
        dropped_info.append(f"{dropped_invalid} rows dropped due to invalid scores.")
        initial_rows = len(df)

    duplicate_ids = df['Student ID'].duplicated()
    if duplicate_ids.any():
        dup_count = duplicate_ids.sum()
        df = df[~duplicate_ids].copy()
        dropped_info.append(f"{dup_count} duplicate rows dropped (kept first occurrence).")

    return df, dropped_info

def print_cleaning_summary(dropped_info):
    if dropped_info:
        print("Data cleaning summary:")
        for msg in dropped_info:
            print(f" - {msg}")
    else:
        print("No rows were dropped during cleaning.")

def check_eligibility(df):
    df['Eligible'] = (df['CGPA'] >= CGPA_MIN) & (df['Attendance'] >= ATTENDANCE_MIN)
    return df

def calculate_scores(df):
    df['Final Score'] = (
        (df['CGPA'] / 10) * WEIGHTS['CGPA'] * 100 +
        (df['Aptitude Score'] / 100) * WEIGHTS['Aptitude Score'] * 100 +
        (df['Technical Test Score'] / 100) * WEIGHTS['Technical Test Score'] * 100 +
        (df['Coding Score'] / 100) * WEIGHTS['Coding Score'] * 100 +
        (df['Communication Score'] / 100) * WEIGHTS['Communication Score'] * 100
    )
    return df

def make_selection(df):
    df['Selected'] = df['Eligible'] & (df['Final Score'] >= SELECTION_CUTOFF)
    df['Status'] = np.where(df['Selected'], 'Selected', 'Not Selected')
    return df

def rank_students(df):
    df = df.sort_values(by='Final Score', ascending=False).reset_index(drop=True)
    df['Rank'] = df.index + 1
    return df

def save_selected(df, output_file):
    selected_df = df[df['Selected']].copy()
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    selected_df.to_csv(output_file, index=False)
    print(f"\nSelected students saved to {output_file} ({len(selected_df)} records).")
