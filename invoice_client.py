import requests
import smtplib
import pdfplumber
import re
from io import BytesIO
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

def fetch_pdf(api_url):
    response = requests.get(api_url)
    if response.status_code == 200:
        return response.content
    else:
        raise Exception(f"Failed to fetch PDF: {response.status_code}")

def extract_text_from_pdf(pdf_bytes):
    text = ""
    with pdfplumber.open(BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def parse_invoice_text_to_json(text):
    try:
        invoice_data = {
            "invoice_id": re.search(r"INVOICE ID:\s*(\w+)", text).group(1),
            "date": re.search(r"DATE:\s*([\d-]+)", text).group(1),
            "total_amount": float(re.search(r"TOTAL AMOUNT:\s*\$?([\d\.]+)", text).group(1)),
            "billing_info": {
                "email": re.search(r"CUSTOMER EMAIL:\s*([\w\.-]+@[\w\.-]+)", text).group(1)
            }
        }
        return invoice_data
    except AttributeError as e:
        raise ValueError(f"Failed to parse invoice text: {e}\nText content:\n{text}")

def send_email(to_email, subject, body, attachment_bytes=None):
    smtp_server = 'smtp.gmail.com'
    smtp_port = 587
    smtp_username = 'onlystudyaadi987@gmail.com'
    smtp_password = 'eeyyndmexryincyy'

    msg = MIMEMultipart()
    msg['From'] = smtp_username
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    if attachment_bytes:
        part = MIMEApplication(attachment_bytes, Name="invoice.pdf")
        part['Content-Disposition'] = 'attachment; filename="invoice.pdf"'
        msg.attach(part)

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(smtp_username, smtp_password)
        server.sendmail(smtp_username, to_email, msg.as_string())

def main():
    try:
        api_url = 'http://127.0.0.1:5000/api/invoice/pdf'
        pdf_bytes = fetch_pdf(api_url)
        
        invoice_text = extract_text_from_pdf(pdf_bytes)
        print("Extracted Text:", invoice_text)
        
        invoice_data = parse_invoice_text_to_json(invoice_text)
        print("Parsed Data:", invoice_data)
        
        to_email = invoice_data['billing_info']['email']
        subject = 'Your Invoice Details'
        body = f"""Invoice Details:
        
        Invoice ID: {invoice_data['invoice_id']}
        Date: {invoice_data['date']}
        Total Amount: ${invoice_data['total_amount']:.2f}
        """
        
        send_email(to_email, subject, body, pdf_bytes)
        print("Email sent successfully!")
        
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()