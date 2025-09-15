from rest_framework import serializers
from .models import MiniProject

class MiniProjectSerializer(serializers.ModelSerializer):
    assigned_to_name = serializers.CharField(source='assigned_to.username', read_only=True)
    
    class Meta:
        model = MiniProject
        fields = ['id', 'title', 'description', 'assigned_to', 'assigned_to_name', 'status', 'priority', 'due_date', 'created_at', 'updated_at']