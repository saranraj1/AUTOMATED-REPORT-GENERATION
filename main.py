import os
import sys

# Add the src directory to the system path to ensure imports work correctly,
# although with __init__.py it should work if run as a module.
# But for simplicity in execution:
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))


from src.ingest.loader import load_data
from src.analysis.stats import calculate_average_temperature
from src.analysis.visualize import create_visualization
from src.reporting.pdf_gen import generate_pdf_report

def main():
    print("Starting Automated Report Generation...")

    # Define paths relative to the project root
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(base_dir, "data", "raw", "weather_data.csv")
    output_file = os.path.join(base_dir, "reports", "final", "Sample-Report.pdf")
    image_output_file = os.path.join(base_dir, "reports", "figures", "temp_trend.png")

    # Step 1: Ingest Data
    print(f"Reading data from: {input_file}")
    df = load_data(input_file)
    
    if df is None:
        print("Failed to load data. Exiting.")
        return

    # Step 2: Analyze Data
    print("Calculating metrics...")
    avg_temp = calculate_average_temperature(df)
    
    if avg_temp is None:
        print("Failed to calculate average temperature. Exiting.")
        return

    print(f"Calculated Average Temperature: {avg_temp:.2f}")
    
    print("Generating visualization...")
    create_visualization(df, image_output_file)

    # Step 3: Generate Report
    print(f"Generating PDF report at: {output_file}")
    generate_pdf_report(avg_temp, output_file, image_output_file)
    
    print("Report generation complete.")

if __name__ == "__main__":
    main()
