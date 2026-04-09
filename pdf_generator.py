from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(order_no, items, total, service, tax, final_total):
    doc = SimpleDocTemplate(f"bill_{order_no}.pdf")
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("Nida Restaurant Bill", styles['Title']))
    content.append(Spacer(1, 10))

    content.append(Paragraph(f"Order Number: {order_no}", styles['Normal']))
    content.append(Spacer(1, 10))

    content.append(Paragraph("Items:", styles['Heading3']))
    for item, qty, price in items:
        if qty > 0:
            content.append(Paragraph(f"{item} x {qty} = ₹{price}", styles['Normal']))

    content.append(Spacer(1, 10))

    content.append(Paragraph(f"Cost: ₹{total}", styles['Normal']))
    content.append(Paragraph(f"Service: ₹{service}", styles['Normal']))
    content.append(Paragraph(f"Tax: ₹{tax}", styles['Normal']))
    content.append(Spacer(1, 10))

    content.append(Paragraph(f"Total: ₹{final_total}", styles['Heading2']))

    doc.build(content)