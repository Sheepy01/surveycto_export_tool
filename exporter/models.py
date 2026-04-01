from django.db import models

class SurveyRecord(models.Model):
    case_no = models.CharField(max_length=100, null=True, blank=True)
    hospital_district = models.CharField(max_length=100, db_index=True)

    starttime = models.DateTimeField(db_index=True)

    instance_id = models.CharField(max_length=200, unique=True)

    raw_data = models.JSONField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.case_no or "No Case"