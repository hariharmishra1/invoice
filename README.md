# Indian Medicine Invoice Generator

A simple Python Flask application to generate GST-compliant medicine invoices as PDF.

## Installation

1. Install Python 3.8 or higher

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:
```bash
python app.py
```

2. Open your browser and go to:
```
http://localhost:5000
```

3. Fill in the invoice form:
   - Seller details (pharmacy name, address, GSTIN, drug license)
   - Buyer details (customer name, address, contact)
   - Invoice details (invoice number, date, supply type)
   - Medicine items (name, HSN code, batch, expiry, quantity, rate, discount, GST rate)

4. Click "Generate PDF Invoice" to download the PDF

5. Print the PDF from your browser or PDF viewer

## Features

- GST-compliant invoice format
- Support for multiple medicine items
- Automatic tax calculation (CGST/SGST)
- PDF generation for printing
- Clean and simple interface

## Notes

- All fields marked with * are required
- GSTIN should be 15 characters
- GST rates supported: 0%, 5%, 12%, 18%
- Supply type: Intra-State (CGST+SGST) or Inter-State (IGST)
