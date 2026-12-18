from datetime import timedelta, date
from django.utils import timezone
from .models import Class
from django.contrib.auth import get_user_model
from django.contrib.sessions.models import Session
from django.utils import timezone

def populate_demo_data(user):
    subjects = {
        "CS341": ("Networks", "YYNYNANYYN"),
        "CS342": ("CN Lab", "YYYYYYYYYY"),
        "CS343": ("OS", "YYYYNYYAYY"),
        "CS344": ("OS Lab", "YYYYYNYYYY"),
    }

    start_dates = {
        "CS341": date(2023, 8, 7),
        "CS342": date(2023, 8, 8),
        "CS343": date(2023, 8, 9),
        "CS344": date(2023, 8, 10),
    }

    records = []

    for cid, (code, attendance) in subjects.items():
        for i, status in enumerate(attendance):
            records.append(
                Class(
                    user=user,
                    date=start_dates[cid] + timedelta(weeks=i),
                    cid=cid,
                    code=code,
                    attendance_status="YES" if status == "Y" else "NO" if status == "N" else "N/A"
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