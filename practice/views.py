from datetime import timedelta

from django.shortcuts import render
from django.utils import timezone

from .models import Language, Session, StuckPoint


def home(request):
    languages = Language.objects.all()
    queue = StuckPoint.objects.filter(status=StuckPoint.Status.RETEST).select_related(
        "language"
    )
    sessions = Session.objects.select_related("language")[:10]

    today = timezone.localdate()
    week_start = today - timedelta(days=today.weekday())
    sessions_this_week = Session.objects.filter(date__gte=week_start).count()
    fixed_points = StuckPoint.objects.filter(status=StuckPoint.Status.FIXED).count()
    retest_points = queue.count()
    total_points = fixed_points + retest_points
    fixed_percent = round(fixed_points * 100 / total_points) if total_points else 0

    return render(
        request,
        "practice/home.html",
        {
            "languages": languages,
            "queue": queue,
            "sessions": sessions,
            "sessions_this_week": sessions_this_week,
            "fixed_points": fixed_points,
            "retest_points": retest_points,
            "fixed_percent": fixed_percent,
        },
    )
