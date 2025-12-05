import csv
from django.http import HttpResponse

def export_to_csv(transactions):
    response = HttpResponse(content_type="text/csv")
    response['Content-Disposition'] = "attachment; filename=transactions.csv"

    writer = csv.writer(response)
    writer.writerow(["Date", "Type", "Category", "Amount", "Description"])

    for t in transactions:
        writer.writerow([
            t.date,
            t.get_type_display(),
            t.category.name if t.category else "",
            t.amount,
            t.description
        ])

    return response
