def calculate_average_temperature(df):
    """
    Calculates the average temperature from the DataFrame.
    
    Args:
        df (pd.DataFrame): The DataFrame containing 'Temperature' column.
        
    Returns:
        float: The average temperature, or None if column missing.
    """
    if 'Temperature' in df.columns:
        avg_temp = df['Temperature'].mean()
        return avg_temp
    else:
        print("Column 'Temperature' not found in the dataset.")
        return None
