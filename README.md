# PDF Invoice Generator

An educational Flask/ReportLab example that generates a sample invoice PDF and a Python client that retrieves and parses it using pdfplumber.

## Local development

```sh
pip install -r requirements.txt
python invoice_api.py
```

In a second terminal, run `python invoice_client.py` for a dry run. The sample uses a fictional recipient; no email is sent by default.

The optional SMTP path requires explicit `SEND_INVOICE_EMAIL=true`, `SMTP_USERNAME`, `SMTP_PASSWORD` and an exact `APPROVED_INVOICE_RECIPIENT` matching the invoice. Never commit credentials. Rotate any previously embedded SMTP password if it was real. Use synthetic data; do not expose financial documents or run the demo against a production service.

This project is for educational purposes only.
