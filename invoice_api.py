from flask import Flask, send_file
import os

app = Flask(__name__)

SAMPLE_PDF = "sample_invoice.pdf"

@app.route('/api/invoice/pdf', methods=['GET'])
def get_invoice_pdf():
    if not os.path.exists(SAMPLE_PDF):

        from reportlab.pdfgen import canvas
        c = canvas.Canvas(SAMPLE_PDF)
        c.drawString(100, 750, "INVOICE ID: INV12345")
        c.drawString(100, 730, "DATE: 2025-03-23")
        c.drawString(100, 710, "TOTAL AMOUNT: $100.50")
        c.drawString(100, 690, "CUSTOMER EMAIL: aadityasinghal77@gmail.com")
        c.save()
    
    return send_file(SAMPLE_PDF, mimetype='application/pdf')    

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)