from datetime import timedelta
from django.utils import timezone
from .models import Class
from django.contrib.auth import get_user_model
from django.contrib.sessions.models import Session
from django.utils import timezone

def populate_demo_data(user):
    subjects = {
        "CS343": ("OS", "YYYYNYYYYY"),
        "CS341": ("Networks", "YYNYNYNYYN"),
        "CS528": ("HPC", "YYYYYYYYYY"),
        "CS245": ("DBMS", "YNYNYNNYNN"),
    }

    today = timezone.localdate()
    records = []

    for cid, (code, attendance) in subjects.items():
        for i, status in enumerate(attendance):
            records.append(
                Class(
                    user=user,
                    date=today - timedelta(days=10-i),
                    cid=cid,
                    code=code,
                    attendance_status="YES" if status == "Y" else "NO"
                )
            )

    Class.objects.bulk_create(records)

def cleanup_expired_demos():
    User = get_user_model()

    User.objects.filter(
        demo_account__expires_at__lte=timezone.now()
    ).delete()

    Session.objects.filter(
        expire_date__lte=timezone.now()
    ).delete()