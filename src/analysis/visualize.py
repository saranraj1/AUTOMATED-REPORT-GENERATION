
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from datetime import datetime
import os

def create_visualization(df, output_path):
    """
    Creates a plot of Temperature over time and saves it.
    
    Args:
        df: pandas DataFrame with 'Date' and 'Temperature' columns.
        output_path: Path where to save the image.
    """
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=df, x='Date', y='Temperature')
    plt.title('Daily Temperature Trend')
    plt.xlabel('Date')
    plt.ylabel('Temperature (°C)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    plt.savefig(output_path)
    plt.close()
    print(f"Visualization saved to {output_path}")
