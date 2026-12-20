from django.db import models


class Language(models.Model):
    name = models.CharField(max_length=50)
    code = models.CharField(max_length=5, unique=True)

    def __str__(self):
        return self.name


class Session(models.Model):
    language = models.ForeignKey(
        Language, on_delete=models.CASCADE, related_name="sessions"
    )
    date = models.DateField()
    theme = models.CharField(max_length=160)
    phrases = models.TextField(blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-date", "-id"]

    def __str__(self):
        return f"{self.language} · {self.theme} · {self.date}"


class StuckPoint(models.Model):
    class Status(models.TextChoices):
        RETEST = "retest", "Retestar"
        FIXED = "fixed", "Corrigido"

    language = models.ForeignKey(
        Language, on_delete=models.CASCADE, related_name="stuck_points"
    )
    term = models.CharField(max_length=160)
    note = models.TextField(blank=True)
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.RETEST
    )
    created_at = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["status", "-created_at", "-id"]

    def __str__(self):
        return f"{self.language} · {self.term} · {self.get_status_display()}"
