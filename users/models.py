from django.contrib.auth import get_user_model
from django.db import models


class Class(models.Model):
    user = models.ForeignKey(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name='classes',
    )

    date = models.DateField()
    cid = models.CharField(max_length=7)
    code = models.CharField(max_length=10)
    attendance_status = models.CharField(max_length=3)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'date', 'cid', 'code'],
                name='the_duplicate_checker'
            )
        ]


class DemoAccount(models.Model):
    user = models.OneToOneField(
        get_user_model(),
        on_delete=models.CASCADE,
        related_name='demo_account'
    )

    expires_at = models.DateTimeField(db_index=True)