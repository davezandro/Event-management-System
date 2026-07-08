from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Registration, Attendance
from .serializers import RegistrationSerializer, AttendanceSerializer


class RegistrationViewSet(viewsets.ModelViewSet):
    queryset = Registration.objects.all()
    serializer_class = RegistrationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def update(self, request, *args, **kwargs):
        registration = self.get_object()

        # Prevent attendees from changing their own status
        if "status" in request.data:
            return Response(
                {"error": "You cannot change your registration status."},
                status=status.HTTP_403_FORBIDDEN,
            )

        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        registration = self.get_object()

        # Already cancelled
        if registration.status == "CANCELLED":
            return Response(
                {"error": "This registration is already cancelled."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Cannot cancel after attendance
        if registration.status == "ATTENDED":
            return Response(
                {"error": "Attended registrations cannot be cancelled."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        registration.status = "CANCELLED"
        registration.save(update_fields=["status"])

        return Response(
            {"message": "Registration cancelled successfully."},
            status=status.HTTP_200_OK,
        )


class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated]