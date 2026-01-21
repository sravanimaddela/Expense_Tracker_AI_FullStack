import pandas as pd
from reportlab.pdfgen import canvas
from django.http import HttpResponse

def export_to_excel(expenses):
    df=pd.DataFrame(list(expenses.values()))
    response=HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition']='attachment; filename=expenses.xlsx'
    df.to_excel(response,index=False)
    return response

def export_to_pdf(expenses):
    response=HttpResponse(content_type='application/pdf')
    response['Content-Disposition']='attachment; filename=expenses.pdf'
    p=canvas.Canvas(response)
    y=750
    for e in expenses:
        p.drawString(50,y,f"{e.description} - {e.amount}")
        y-=20
    p.save()
    return response
