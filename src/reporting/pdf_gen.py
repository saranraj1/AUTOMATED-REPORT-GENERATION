from fpdf import FPDF
import os

class WeatherReportPDF(FPDF):
    def header(self):
        # Logo could go here
        self.set_font('Arial', 'B', 16)
        # Title
        self.cell(0, 10, 'Automated Weather Report', 0, 1, 'C')
        self.ln(10)

    def footer(self):
        # Position at 1.5 cm from bottom
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        # Page number
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')


def generate_pdf_report(average_temp, output_path, image_path=None):
    """
    Generates a PDF report with the average temperature and an optional graph.
    
    Args:
        average_temp (float): The calculated average temperature.
        output_path (str): The file path to save the PDF.
        image_path (str): The file path to the visualization image.
    """
    pdf = WeatherReportPDF()
    pdf.add_page()
    pdf.set_font('Arial', '', 12)
    
    pdf.cell(0, 10, f'Analysis Results:', 0, 1)
    pdf.cell(0, 10, f'Average Temperature for the period: {average_temp:.2f} C', 0, 1)
    
    if image_path and os.path.exists(image_path):
        pdf.ln(10)
        pdf.cell(0, 10, 'Visualization:', 0, 1)
        # Position image below text
        pdf.image(image_path, x=10, y=pdf.get_y(), w=190)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    try:
        pdf.output(output_path)
        print(f"Report generated successfully at: {output_path}")
    except Exception as e:
        print(f"Error generating PDF: {e}")
