# PDF Invoice Generator and Emailer

This project demonstrates a simple workflow for generating, serving, and emailing PDF invoices. It consists of two main components:

1. **Flask API (`invoice_api.py`)**
2. **Client Script (`invoice_client.py`)**

---

## Features

### Flask API (`invoice_api.py`)
- **Endpoint**: `/api/invoice/pdf`
  - Responds to `GET` requests.
  - Generates a sample invoice PDF if it doesn't already exist.
  - Serves the PDF file as a downloadable response.
- **PDF Generation**:
  - Uses the `reportlab` library to create a PDF with hardcoded invoice details (e.g., invoice ID, date, total amount, customer email).

### Client Script (`invoice_client.py`)
- **Fetch PDF**:
  - Sends a `GET` request to the Flask API to fetch the invoice PDF.
- **Extract Text**:
  - Uses the `pdfplumber` library to extract text content from the fetched PDF.
- **Parse Invoice Data**:
  - Extracts structured data (e.g., invoice ID, date, total amount, customer email) from the text using regular expressions.
- **Send Email**:
  - Sends the extracted invoice details and the PDF as an email attachment using the `smtplib` library.

---

## How to Run

### Prerequisites
- Python 3.7+
- Install the required Python packages:
  ```bash
  pip install -r requirements.txt
  ```

### Running the Flask API
1. Navigate to the project directory.
2. Run the `invoice_api.py` file:
   ```bash
   python invoice_api.py
   ```
3. The API will be available at `http://127.0.0.1:5000`.

### Running the Client Script
1. Ensure the Flask API is running.
2. Run the `invoice_client.py` file:
   ```bash
   python invoice_client.py
   ```
3. The script will:
   - Fetch the invoice PDF from the API.
   - Extract and parse the invoice details.
   - Email the invoice to the customer.

---

## File Descriptions

### `invoice_api.py`
- Sets up a Flask API to generate and serve a sample invoice PDF.

### `invoice_client.py`
- A client script that fetches the PDF from the API, extracts its data, and emails it to the customer.

---

## Example Output

### Extracted Invoice Data
```
Extracted Text: INVOICE ID: INV12345
DATE: 2025-03-23
TOTAL AMOUNT: $100.50
CUSTOMER EMAIL: aadityasinghal77@gmail.com

Parsed Data: {'invoice_id': 'INV12345', 'date': '2025-03-23', 'total_amount': 100.5, 'billing_info': {'email': 'aadityasinghal77@gmail.com'}}
```

### Email Sent
```
Email sent successfully!
```

---

## Notes
- Update the SMTP credentials in `invoice_client.py` before running the email functionality.
- Ensure the `reportlab` and `pdfplumber` libraries are installed for PDF generation and extraction.

---

## License
This project is for educational purposes only.