"""
wrangling_tasks.py — Production Data Wrangling with Pandas at Scale
Data Science Club (DSC KLE) — Sprint Challenge Week 3

Instructions for Recruits:
1. Update STUDENT_USN with your KLE USN.
2. Complete the functions marked with # TODO:
   - optimize_memory(df)
   - clean_and_impute(df)
   - build_device_pivot(df)
3. Verify your solution locally:
   python verify_submission.py
   or
   pytest test_wrangling.py -v
"""

from typing import Tuple
import pandas as pd
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER
# ==============================================================================
STUDENT_USN = "01FE25BCI025"  # e.g., "01FE25BCS122"


def optimize_memory(df: pd.DataFrame) -> Tuple[pd.DataFrame, float]:

    # Calculate initial memory usage
    initial_memory = df.memory_usage(deep=True).sum()

    # Create a copy so the original DataFrame is not modified
    df = df.copy()

    # Convert float64 columns to float32
    df['temperature'] = df['temperature'].astype('float32')
    df['voltage'] = df['voltage'].astype('float32')

    # Convert int64 column to int16
    df['error_code'] = df['error_code'].astype('int16')

    # Convert string columns to category
    df['status'] = df['status'].astype('category')
    df['operating_mode'] = df['operating_mode'].astype('category')

    # Calculate optimized memory usage
    optimized_memory = df.memory_usage(deep=True).sum()

    # Calculate percentage memory reduction
    reduction = ((initial_memory - optimized_memory) / initial_memory) * 100

    return df, reduction

  
def clean_and_impute(df: pd.DataFrame) -> pd.DataFrame:

    # Create a copy of the original DataFrame
    df = df.copy()

    # 1. Convert timestamp into datetime format
    df['timestamp'] = pd.to_datetime(
        df['timestamp'], format='mixed'
    )

    # 2. Convert status values into uppercase
    df['status'] = df['status'].str.upper()

    # 3. Remove duplicate records
    df = df.drop_duplicates()

    # 4. Fill missing temperature using forward fill within each device
    df['temperature'] = (
        df.groupby('device_id')['temperature']
        .ffill()
    )

    # Fill remaining missing temperatures with overall median
    df['temperature'] = df['temperature'].fillna(
        df['temperature'].median()
    )

    # 5. Fill missing voltage using median of each device
    df['voltage'] = df['voltage'].fillna(
        df.groupby('device_id')['voltage'].transform('median')
    )

    return df

def build_device_pivot(df: pd.DataFrame) -> pd.DataFrame:
    """
    Construct a summary pivot table:
    - Index: 'operating_mode'
    - Columns: 'status'
    - Values: 'temperature'
    - Aggregation function: 'mean' (rounded to 2 decimal places)
    - Fill any missing combinations with 0.0
    
    Args:
        df (pd.DataFrame): Cleaned telemetry DataFrame
        
    Returns:
        pd.DataFrame: Pivot table DataFrame
    """
    # TODO: Implement pd.pivot_table with mean aggregation
    raise NotImplementedError("Task 3: Implement build_device_pivot")
