from django.shortcuts import render

from .models import Language, Session, StuckPoint


def home(request):
    languages = Language.objects.all()
    queue = StuckPoint.objects.filter(status=StuckPoint.Status.RETEST).select_related(
        "language"
    )
    sessions = Session.objects.select_related("language")[:10]
    return render(
        request,
        "practice/home.html",
        {"languages": languages, "queue": queue, "sessions": sessions},
    )
