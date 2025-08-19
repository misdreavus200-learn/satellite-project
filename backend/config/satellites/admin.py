from django.contrib import admin
from .models import Satellite

@admin.register(Satellite)
class SatelliteAdmin(admin.ModelAdmin):
    list_display = ("name", "norad_id", "epoch", "mean_motion", "rev_number")
    search_fields = ("name", "norad_id")
