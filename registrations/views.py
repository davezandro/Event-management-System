from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Registration, Attendance
from .serializers import RegistrationSerializer, AttendanceSerializer


class RegistrationViewSet(viewsets.ModelViewSet):
    queryset = Registration.objects.all()   # <-- Put this back
    serializer_class = RegistrationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated]