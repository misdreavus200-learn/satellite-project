import requests
from django.core.management.base import BaseCommand
from satellites.models import Satellite
from datetime import datetime, timedelta, timezone


class Command(BaseCommand):
    help = 'Fetch TLE data from Celestrak and store in DB'

    def handle(self, *args, **kwargs):
        url = "https://celestrak.org/NORAD/elements/gp.php?GROUP=active&FORMAT=tle"
        self.stdout.write(f"Fetching TLE from {url}")
        res = requests.get(url)
        res.raise_for_status()

        lines = res.text.strip().splitlines()
        for i in range(0, len(lines), 3):
            try:
                name = lines[i].strip()
                line1 = lines[i + 1].strip()
                line2 = lines[i + 2].strip()

                # NORAD ID
                norad_id = int(line1[2:7])

                # Epoch (YYDDD.DDDDDDDD)
                epoch_year = int(line1[18:20])
                epoch_day = float(line1[20:32])
                year = 2000 + epoch_year if epoch_year < 57 else 1900 + epoch_year
                epoch = datetime(year, 1, 1, tzinfo=timezone.utc) + timedelta(days=epoch_day - 1)

                # Orbital elements
                inclination = float(line2[8:16])
                raan = float(line2[17:25])   # Right Ascension of Ascending Node
                eccentricity = float("." + line2[26:33])
                arg_perigee = float(line2[34:42])
                mean_anomaly = float(line2[43:51])
                mean_motion = float(line2[52:63])

                sat, created = Satellite.objects.update_or_create(
                    norad_id=norad_id,
                    defaults={
                        "name": name,
                        "line1": line1,
                        "line2": line2,
                        "epoch": epoch,
                        "inclination": inclination,
                        "raan": raan,
                        "eccentricity": eccentricity,
                        "arg_perigee": arg_perigee,
                        "mean_anomaly": mean_anomaly,
                        "mean_motion": mean_motion,
                    },
                )
                self.stdout.write(self.style.SUCCESS(f"Saved {name} ({norad_id})"))

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error parsing {lines[i]} : {e}"))

