from fpdf import FPDF
from datetime import datetime

class ERIA_Report(FPDF):
    def __init__(self):
        super().__init__()
        # Map the Variable font to the 'Regular' style
        self.add_font("NotoSerif", "", "fonts/NotoSerif-VariableFont_wdth,wght.ttf")

        # Map the Italic Variable font to the 'B' (Bold) style
        self.add_font("NotoSerif", "B", "fonts/NotoSerif-VariableFont_wdth,wght.ttf")
        
        # Map the Italic Variable font to the 'I' (Italic) style
        self.add_font("NotoSerif", "I", "fonts/NotoSerif-Italic-VariableFont_wdth,wght.ttf")

    def header(self):
        self.set_font("NotoSerif", "B", 10)
        self.cell(0, 10, "ERIA - Education Regulation Impact Report", border=False, ln=True, align="R")
        self.ln(5)

def generate_report(results):
    pdf = ERIA_Report()
    pdf.add_page()
    
    # Title Page
    pdf.set_font("NotoSerif", "B", 24)
    pdf.cell(0, 20, "Regulation Analysis Report", ln=True, align="C")
    pdf.set_font("NotoSerif", "", 12)
    pdf.cell(0, 10, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}", ln=True, align="C")
    pdf.ln(20)

    # 1. Summary
    pdf.set_font("NotoSerif", "B", 16)
    pdf.cell(0, 10, "1. Executive Summary", ln=True)
    pdf.set_font("NotoSerif", "", 12)
    summary_data = results.get('summary') or {}
    pdf.multi_cell(0, 8, summary_data.get('summary', 'No summary available.'))
    pdf.ln(10)

    # 2. Stakeholder Impact
    pdf.set_font("NotoSerif", "B", 16)
    pdf.cell(0, 10, "2. Stakeholder Impact", ln=True)
    pdf.set_font("NotoSerif", "", 11)
    
    impact_data = results.get('impact') or {}
    stakeholders = impact_data.get('stakeholders', [])
    
    if not stakeholders:
        pdf.cell(0, 8, "No stakeholder impact data available.", ln=True)
    else:
        for s in stakeholders:
            pdf.set_font("NotoSerif", "B", 11)
            group = s.get('group', 'Unknown')
            impact = s.get('impact', 'neutral').capitalize()
            pdf.cell(0, 8, f"{group} - Impact: {impact}", ln=True)
            pdf.set_font("NotoSerif", "", 11)
            pdf.multi_cell(0, 7, s.get('reason', ''))
            pdf.ln(2)
            
    pdf_output = pdf.output()
    return bytes(pdf_output) # fpdf2 returns bytes by default in modern versions