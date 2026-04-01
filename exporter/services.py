import requests
from requests.auth import HTTPBasicAuth
from datetime import datetime
from django.conf import settings
from .models import SurveyRecord


def parse_date(date_str):
    try:
        return datetime.strptime(date_str, "%b %d, %Y %I:%M:%S %p")
    except:
        return None


def sync_surveycto():
    url = f"https://{settings.SURVEYCTO_SERVER}/api/v1/forms/data/wide/json/{settings.FORM_ID}"

    response = requests.get(
        url,
        auth=HTTPBasicAuth(
            settings.SURVEYCTO_USERNAME,
            settings.SURVEYCTO_PASSWORD
        )
    )

    data = response.json()

    new_count = 0

    for entry in data:
        instance_id = entry.get("KEY")

        if not instance_id:
            continue

        if SurveyRecord.objects.filter(instance_id=instance_id).exists():
            continue

        starttime = parse_date(entry.get("starttime"))

        SurveyRecord.objects.create(
            case_no=entry.get("case_no"),
            hospital_district=entry.get("hospital_district"),
            starttime=starttime,
            instance_id=instance_id,
            raw_data=entry
        )

        new_count += 1

    return new_count