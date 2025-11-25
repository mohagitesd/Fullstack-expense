from django.db import models
import uuid

class Transaction(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4,editable=False)
    text = models.CharField(max_length=255)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    create_at = models.DateTimeField(auto_now_add=True)

    # Optional: Define default ordering for the model
    class Meta:
        ordering = ['-create_at']

    def __str__(self):
        return f"{self.text}" ({self.amount})