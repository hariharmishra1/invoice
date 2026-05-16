from flask import Flask, request, send_file, render_template_string
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer
)
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from datetime import datetime
import io

app = Flask(__name__)

# =========================================================
# HTML PAGE
# =========================================================

HTML_PAGE = """

<!DOCTYPE html>
<html>

<head>

<title>S.K. Medical Store Invoice</title>

<style>

body{
    font-family:Arial;
    background:#f5f5f5;
    margin:20px;
}

.container{
    background:white;
    padding:20px;
    border-radius:10px;
    box-shadow:0px 0px 10px rgba(0,0,0,0.1);
}

h2{
    text-align:center;
    font-size:34px;
    font-weight:bold;
    margin-bottom:5px;
}

.address{
    text-align:center;
    font-size:14px;
    margin-bottom:20px;
}

label{
    font-weight:bold;
    display:block;
    margin-top:10px;
}

input{
    width:100%;
    padding:8px;
    border:1px solid #ccc;
    border-radius:4px;
    box-sizing:border-box;
}

.top-grid{
    display:grid;
    grid-template-columns:1fr 1fr;
    gap:20px;
}

table{
    width:100%;
    border-collapse:collapse;
    margin-top:15px;
}

th, td{
    border:1px solid #999;
    padding:5px;
    text-align:center;
    font-size:13px;
}

th{
    background:#eaeaea;
}

.med-input{
    border:none;
    width:100%;
    padding:5px;
}

.btn{
    background:#007bff;
    color:white;
    padding:10px 15px;
    border:none;
    border-radius:5px;
    cursor:pointer;
    margin-top:15px;
}

.btn:hover{
    background:#0056b3;
}

</style>

</head>

<body>

<div class="container">

<h2>S.K. MEDICAL STORE</h2>

<div class="address">
95/82, 7A Nai Chungi, Jajmau, Kanpur
</div>

<form method="POST" action="/generate_pdf">

<div class="top-grid">

<div>

<label>Patient Name</label>
<input type="text" name="patient_name">

<label>Patient Address</label>
<input type="text" name="patient_address">

<label>Doctor Name</label>
<input type="text" name="doctor_name">

</div>

<div>

<label>Invoice No.</label>
<input type="text" name="invoice_no" value="A001350">

<label>Date</label>
<input type="date" name="invoice_date">

<label>Contact</label>
<input type="text" name="contact">

</div>

</div>

<h3>Medicine Details</h3>

<table>

<thead>

<tr>
<th>Qty</th>
<th>Product</th>
<th>Batch</th>
<th>Exp.</th>
<th>HSN</th>
<th>MRP</th>
<th>Dis%</th>
<th>SGST%</th>
<th>CGST%</th>
</tr>

</thead>

<tbody id="medicine_rows">

<tr>

<td><input class="med-input" name="qty_0"></td>
<td><input class="med-input" name="product_0"></td>
<td><input class="med-input" name="batch_0"></td>
<td><input class="med-input" name="exp_0"></td>
<td><input class="med-input" name="hsn_0"></td>
<td><input class="med-input" name="mrp_0"></td>
<td><input class="med-input" name="dis_0"></td>
<td><input class="med-input" name="sgst_0"></td>
<td><input class="med-input" name="cgst_0"></td>

</tr>

</tbody>

</table>

<button type="button" class="btn" onclick="addMedicineRow()">
+ Add Medicine
</button>

<br>

<button type="submit" class="btn">
Generate GST Invoice PDF
</button>

</form>

</div>

<script>

let rowCount = 1;

function addMedicineRow(){

    let row = `
    <tr>

    <td><input class="med-input" name="qty_${rowCount}"></td>
    <td><input class="med-input" name="product_${rowCount}"></td>
    <td><input class="med-input" name="batch_${rowCount}"></td>
    <td><input class="med-input" name="exp_${rowCount}"></td>
    <td><input class="med-input" name="hsn_${rowCount}"></td>
    <td><input class="med-input" name="mrp_${rowCount}"></td>
    <td><input class="med-input" name="dis_${rowCount}"></td>
    <td><input class="med-input" name="sgst_${rowCount}"></td>
    <td><input class="med-input" name="cgst_${rowCount}"></td>

    </tr>
    `;

    document.getElementById("medicine_rows")
    .insertAdjacentHTML("beforeend", row);

    rowCount++;
}

</script>

</body>

</html>

"""

# =========================================================
# HOME
# =========================================================

@app.route('/')
def home():
    return render_template_string(HTML_PAGE)

# =========================================================
# PDF GENERATION
# =========================================================

@app.route('/generate_pdf', methods=['POST'])
def generate_pdf():

    buffer = io.BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=10,
        leftMargin=10,
        topMargin=10,
        bottomMargin=10
    )

    styles = getSampleStyleSheet()

    elements = []

    # =====================================================
    # STORE NAME
    # =====================================================

    shop_name = Paragraph(
        """
        <para align=center leading="32">
        <font name="Helvetica-Bold" size="24">
        S.K. MEDICAL STORE
        </font>
        </para>
        """,
        styles['Normal']
    )

    elements.append(shop_name)

    elements.append(Spacer(1, 12))

    address = Paragraph(
        """
        <para align=center leading="16">
        <font size="11">
        95/82, 7A Nai Chungi, Jajmau, Kanpur
        </font>
        </para>
        """,
        styles['Normal']
    )

    elements.append(address)

    elements.append(Spacer(1, 10))

    # =====================================================
    # HEADER DETAILS
    # =====================================================

    header_table = Table([

        [
            Paragraph(
                "<b>GST No. :</b> 09AIXPA4605Q2ZK",
                styles['Normal']
            ),

            Paragraph(
                "<para align=right><b>Mob :</b> 9839212100</para>",
                styles['Normal']
            )
        ],

        [
            Paragraph(
                "<b>DL No. :</b> UP78210002967",
                styles['Normal']
            ),

            Paragraph(
                "<para align=right><b>State :</b> UP</para>",
                styles['Normal']
            )
        ],

        [
            "",
            Paragraph(
                "<para align=right><b>State Code :</b> 09</para>",
                styles['Normal']
            )
        ]

    ], colWidths=[110*mm, 70*mm])

    header_table.setStyle(TableStyle([

        ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),

        ('FONTSIZE', (0,0), (-1,-1), 9),

        ('BOTTOMPADDING', (0,0), (-1,-1), 4),

        ('LINEBELOW', (0,2), (-1,2), 1, colors.black),

    ]))

    elements.append(header_table)

    elements.append(Spacer(1, 10))

    # =====================================================
    # GST INVOICE HEADER
    # =====================================================

    invoice_no = request.form.get("invoice_no", "A001350")

    invoice_table = Table([
        [
            Paragraph(
                """
                <para align=center>
                <font size="15">
                <b>GST INVOICE</b>
                </font>
                </para>
                """,
                styles['Normal']
            ),

            Paragraph(
                f"""
                <para align=right>
                <font size="11">
                <b>Invoice No. : {invoice_no}</b>
                </font>
                </para>
                """,
                styles['Normal']
            )
        ]
    ], colWidths=[110*mm, 70*mm])

    invoice_table.setStyle(TableStyle([

        ('BACKGROUND', (0,0), (-1,-1), colors.lightgrey),

        ('BOX', (0,0), (-1,-1), 1, colors.black),

        ('BOTTOMPADDING', (0,0), (-1,-1), 8),

        ('TOPPADDING', (0,0), (-1,-1), 8),

    ]))

    elements.append(invoice_table)

    elements.append(Spacer(1, 10))

    # =====================================================
    # PATIENT DETAILS
    # =====================================================

    patient_table = Table([

        [
            "Patient Name : " + request.form.get("patient_name", ""),
            "Date : " + (
                request.form.get("invoice_date")
                if request.form.get("invoice_date")
                else datetime.now().strftime("%d-%m-%Y")
            )
        ],

        [
            "Address : " + request.form.get("patient_address", ""),
            "Contact : " + request.form.get("contact", "")
        ],

        [
            "Doctor Name : " + request.form.get("doctor_name", ""),
            ""
        ]

    ], colWidths=[120*mm, 60*mm])

    patient_table.setStyle(TableStyle([

        ('GRID', (0,0), (-1,-1), 1, colors.black),

        ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),

        ('FONTSIZE', (0,0), (-1,-1), 9),

        ('BOTTOMPADDING', (0,0), (-1,-1), 7),

        ('TOPPADDING', (0,0), (-1,-1), 7),

    ]))

    elements.append(patient_table)

    elements.append(Spacer(1, 12))

    # =====================================================
    # MEDICINE TABLE
    # =====================================================

    medicine_data = [[
        "Qty",
        "Product",
        "Batch",
        "Exp.",
        "HSN",
        "MRP",
        "Dis%",
        "SGST%",
        "CGST%",
        "Amount"
    ]]

    subtotal = 0
    sgst_total = 0
    cgst_total = 0

    i = 0

    while True:

        product = request.form.get(f'product_{i}')

        if product is None:
            break

        if product.strip() == "":
            i += 1
            continue

        qty = float(request.form.get(f'qty_{i}', 0) or 0)
        batch = request.form.get(f'batch_{i}', '')
        exp = request.form.get(f'exp_{i}', '')
        hsn = request.form.get(f'hsn_{i}', '')
        mrp = float(request.form.get(f'mrp_{i}', 0) or 0)
        dis = float(request.form.get(f'dis_{i}', 0) or 0)
        sgst = float(request.form.get(f'sgst_{i}', 0) or 0)
        cgst = float(request.form.get(f'cgst_{i}', 0) or 0)

        taxable = qty * mrp

        discount = taxable * dis / 100

        taxable_amount = taxable - discount

        sgst_amount = taxable_amount * sgst / 100

        cgst_amount = taxable_amount * cgst / 100

        total = taxable_amount + sgst_amount + cgst_amount

        subtotal += taxable_amount
        sgst_total += sgst_amount
        cgst_total += cgst_amount

        medicine_data.append([
            str(int(qty)),
            product,
            batch,
            exp,
            hsn,
            f"{mrp:.2f}",
            f"{dis:.2f}%",
            f"{sgst:.2f}%",
            f"{cgst:.2f}%",
            f"{total:.2f}"
        ])

        i += 1

    medicine_table = Table(
        medicine_data,
        repeatRows=1,
        colWidths=[
            12*mm,
            42*mm,
            18*mm,
            16*mm,
            16*mm,
            16*mm,
            14*mm,
            14*mm,
            14*mm,
            22*mm
        ]
    )

    medicine_table.setStyle(TableStyle([

        ('GRID', (0,0), (-1,-1), 1, colors.black),

        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#d9d9d9")),

        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),

        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),

        ('FONTSIZE', (0,0), (-1,-1), 8),

        ('ALIGN', (0,0), (-1,-1), 'CENTER'),

        ('ALIGN', (5,1), (-1,-1), 'RIGHT'),

        ('BOTTOMPADDING', (0,0), (-1,0), 8),

        ('TOPPADDING', (0,1), (-1,-1), 5),

        ('BOTTOMPADDING', (0,1), (-1,-1), 5),

        ('LEFTPADDING', (0,0), (-1,-1), 4),

        ('RIGHTPADDING', (0,0), (-1,-1), 4),

    ]))

    elements.append(medicine_table)

    elements.append(Spacer(1, 12))

    # =====================================================
    # TOTALS
    # =====================================================

    grand_total = subtotal + sgst_total + cgst_total

    totals_table = Table([

        ["Sub Total", f"{subtotal:.2f}"],
        ["SGST PAYABLE", f"{sgst_total:.2f}"],
        ["CGST PAYABLE", f"{cgst_total:.2f}"],
        ["Grand Total", f"{grand_total:.2f}"]

    ], colWidths=[150*mm, 30*mm])

    totals_table.setStyle(TableStyle([

        ('GRID', (0,0), (-1,-1), 1, colors.black),

        ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),

        ('ALIGN', (1,0), (1,-1), 'RIGHT'),

        ('BACKGROUND', (0,3), (-1,3), colors.lightgrey),

        ('BOTTOMPADDING', (0,0), (-1,-1), 6),

        ('TOPPADDING', (0,0), (-1,-1), 6),

    ]))

    elements.append(totals_table)

    elements.append(Spacer(1, 18))

    # =====================================================
    # FOOTER
    # =====================================================

    footer = Table([
        [

            Paragraph(
                """
                <font size="9">
                <b>Terms & Conditions</b><br/><br/>
                1. Goods once sold will not be taken back.<br/>
                2. All disputes are subject to Kanpur jurisdiction.
                </font>
                """,
                styles['Normal']
            ),

            Paragraph(
                """
                <para align=right>
                <font size="10">
                <b>For :- S.K. Medical Store</b><br/><br/><br/><br/><br/>
                Authorized Signature
                </font>
                </para>
                """,
                styles['Normal']
            )

        ]
    ], colWidths=[100*mm, 80*mm])

    footer.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))

    elements.append(footer)

    # =====================================================
    # BUILD PDF
    # =====================================================

    doc.build(elements)

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="medical_invoice.pdf",
        mimetype='application/pdf'
    )

# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":
    app.run(debug=True)