from django.contrib import admin

from .models import Language, Session, StuckPoint

admin.site.register(Language)
admin.site.register(Session)
admin.site.register(StuckPoint)
