from django.shortcuts import render
from django.http import HttpResponse
from .models import SurveyRecord
import pandas as pd


def home(request):
    districts = SurveyRecord.objects.values_list(
        'hospital_district', flat=True
    ).distinct()

    return render(request, "home.html", {"districts": districts})


def download_data(request):
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")
    district = request.GET.get("district")
    file_type = request.GET.get("file_type")

    qs = SurveyRecord.objects.all()

    if start_date and end_date:
        qs = qs.filter(starttime__date__range=[start_date, end_date])

    if district:
        qs = qs.filter(hospital_district=district)

    data = [obj.raw_data for obj in qs]

    df = pd.DataFrame(data)

    if file_type == "xlsx":
        response = HttpResponse(
            content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        response["Content-Disposition"] = "attachment; filename=data.xlsx"
        df.to_excel(response, index=False)

    else:
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = "attachment; filename=data.csv"
        df.to_csv(response, index=False)

    return response