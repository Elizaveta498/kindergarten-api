from rest_framework import serializers
from .models import Group, Child, Attendance

class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = '__all__'

class ChildSerializer(serializers.ModelSerializer):
    group_name = serializers.CharField(source='group.name', read_only=True)

    class Meta:
        model = Child
        fields = ['id', 'group', 'group_name', 'first_name', 'last_name',
                  'birth_date', 'parent_phone', 'enrolled_at']

class AttendanceSerializer(serializers.ModelSerializer):
    child_name = serializers.CharField(source='child.__str__', read_only=True)

    class Meta:
        model = Attendance
        fields = ['id', 'child', 'child_name', 'date', 'is_present', 'note']