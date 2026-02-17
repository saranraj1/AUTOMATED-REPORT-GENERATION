import pandas as pd
import os

def load_data(filepath):
    """
    Loads a CSV file into a Pandas DataFrame.
    
    Args:
        filepath (str): The path to the CSV file.
        
    Returns:
        pd.DataFrame: The loaded data, or None if an error occurs.
    """
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return None
        
    try:
        df = pd.read_csv(filepath)
        print(f"Successfully loaded data from {filepath}")
        return df
    except Exception as e:
        print(f"Error loading file: {e}")
        return None
