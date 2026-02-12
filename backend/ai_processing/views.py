from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .verification import detect_violence_in_video
import tempfile
from django.conf import settings

# helper: find nearest police station
def _haversine(lat1, lon1, lat2, lon2):
    from math import radians, cos, sin, asin, sqrt
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))
    km = 6371 * c
    return km

class ViolenceDetectView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        f = request.FILES.get('video')
        if not f:
            return Response({'error':'video required'}, status=status.HTTP_400_BAD_REQUEST)
        tmp = tempfile.NamedTemporaryFile(delete=False)
        for chunk in f.chunks():
            tmp.write(chunk)
        tmp.flush()
        confidence = detect_violence_in_video(tmp.name)
        # threshold example
        threshold = 0.6
        alert = confidence >= threshold
        result = {'confidence': confidence, 'alert': alert}
        if alert:
            # try to locate nearest police station using provided lat/lon
            lat = request.data.get('latitude') or request.data.get('lat')
            lon = request.data.get('longitude') or request.data.get('lon')
            try:
                lat = float(lat) if lat is not None else None
                lon = float(lon) if lon is not None else None
            except Exception:
                lat = lon = None

            if lat is not None and lon is not None:
                try:
                    from police.models import PoliceStation, ViolenceAlert
                    stations = list(PoliceStation.objects.all())
                    best = None
                    best_d = None
                    for s in stations:
                        d = _haversine(lat, lon, float(s.latitude), float(s.longitude))
                        if best_d is None or d < best_d:
                            best_d = d
                            best = s
                    if best:
                        alert_obj = ViolenceAlert.objects.create(
                            police_station=best,
                            latitude=lat,
                            longitude=lon,
                            confidence=confidence,
                            video_file=f
                        )
                        result['nearest_police'] = {'id': best.id, 'name': best.name, 'distance_km': best_d}
                        result['alert_id'] = alert_obj.id
                        # notify police via email (if configured)
                        try:
                            from notifications.utils import send_police_alert_notification
                            if best.email:
                                send_police_alert_notification(best.email, alert_obj)
                        except Exception:
                            pass
                except Exception:
                    # if police models aren't available or DB error, ignore and continue
                    pass

        return Response(result)
