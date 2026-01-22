from django.db import models

class AuditLog(models.Model):
    event_type = models.CharField(max_length=50)
    transaction_id = models.IntegerField(null=True, blank=True)
    details = models.JSONField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.event_type} - {self.timestamp}"
