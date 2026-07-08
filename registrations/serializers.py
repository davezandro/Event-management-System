from django.utils import timezone
from rest_framework import serializers
from .models import Registration, Attendance


class RegistrationSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source="user.username")

    class Meta:
        model = Registration
        fields = "__all__"
        read_only_fields = ("user", "registered_at")

    def validate(self, attrs):
        request = self.context["request"]
        event = attrs.get("event")

        # Only check these when creating a registration
        if self.instance is None:

            # Prevent duplicate registration
            if Registration.objects.filter(
                user=request.user,
                event=event
            ).exists():
                raise serializers.ValidationError(
                    "You have already registered for this event."
                )

            # Event already started
            if event.start_date <= timezone.now():
                raise serializers.ValidationError(
                    "Registration is closed because the event has already started."
                )

            # Event cancelled
            if event.status == "CANCELLED":
                raise serializers.ValidationError(
                    "You cannot register for a cancelled event."
                )

        return attrs

    def validate_status(self, value):

        if self.instance:

            # Cannot modify an attended registration
            if self.instance.status == "ATTENDED":
                raise serializers.ValidationError(
                    "This registration is already completed."
                )

            # Cannot move from cancelled to attended
            if (
                self.instance.status == "CANCELLED"
                and value == "ATTENDED"
            ):
                raise serializers.ValidationError(
                    "Cancelled registrations cannot attend an event."
                )

        return value


class AttendanceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Attendance
        fields = "__all__"