from django.contrib import admin
from .models import Category, Venue, Event

admin.site.register(Category)
admin.site.register(Venue)
# admin.site.register(Event)

from django.contrib import admin
from .models import Category, Venue, Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "organizer",
        "status",
        "start_date",
        "end_date",
    )

    list_filter = (
        "status",
        "category",
    )

    search_fields = (
        "title",
        "description",
    )