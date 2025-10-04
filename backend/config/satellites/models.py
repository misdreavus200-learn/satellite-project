from django.db import models

class Satellite(models.Model):
    name = models.CharField(max_length=100)
    norad_id = models.IntegerField(unique=True)
    epoch = models.DateTimeField()

    # Orbit elements (from TLE)
    inclination = models.FloatField()       # degrees
    raan = models.FloatField()              # Right Ascension of Ascending Node
    eccentricity = models.FloatField()      # (decimal, not 7-digit int)
    arg_perigee = models.FloatField()       # Argument of perigee
    mean_anomaly = models.FloatField()      # degrees
    mean_motion = models.FloatField()       # revolutions per day
    rev_number = models.IntegerField(null=True, blank=True)      # revolution number at epoch

    line1 = models.TextField()
    line2 = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.norad_id})"
