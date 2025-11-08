from django.db import models
from django.conf import settings
from django.utils import timezone

class FAQUsage(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    count = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ('user', 'date')
        verbose_name = "FAQ Usage"
        verbose_name_plural = "FAQ Usages"

    def __str__(self):
        return f"{self.user.username} - {self.date} - {self.count}"
