from django.db import models
from django.urls import reverse, NoReverseMatch

class Menu(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Menu name")

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    menu = models.ForeignKey(
        Menu,
        related_name="items",
        on_delete=models.CASCADE
    )
    parent = models.ForeignKey(
        "self",
        blank=True,
        null=True,
        related_name="subitems",
        on_delete=models.CASCADE
    )
    title = models.CharField(max_length=200)
    url = models.CharField(max_length=200, blank=True, help_text="Direct URL (optional)")
    named_url = models.CharField(
        max_length=200, blank=True,
        help_text="Named Django URL (optional)"
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("order",)

    def __str__(self):
        return self.title

    def get_url(self):
        if self.named_url:
            try:
                return reverse(self.named_url)
            except NoReverseMatch:
                pass
        if self.url:
            return self.url

        return "#"

