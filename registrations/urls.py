from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import RegistrationViewSet, AttendanceViewSet

router = DefaultRouter()
router.register(r"registrations", RegistrationViewSet)
router.register(r"attendance", AttendanceViewSet)

urlpatterns = router.urls