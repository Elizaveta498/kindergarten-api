from rest_framework import viewsets
from .models import Group, Child, Attendance
from .serializers import GroupSerializer, ChildSerializer, AttendanceSerializer

class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer

class ChildViewSet(viewsets.ModelViewSet):
    queryset = Child.objects.select_related('group').all()
    serializer_class = ChildSerializer

class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.select_related('child').all()
    serializer_class = AttendanceSerializer