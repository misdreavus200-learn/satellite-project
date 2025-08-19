from rest_framework import generics
from .models import Satellite
from .serializers import SatelliteSerializer

class SatelliteListView(generics.ListAPIView):
    queryset = Satellite.objects.all().order_by("-epoch")
    serializer_class = SatelliteSerializer
