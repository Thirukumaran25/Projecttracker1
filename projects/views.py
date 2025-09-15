from rest_framework import viewsets, permissions
from .models import MiniProject
from .serializers import MiniProjectSerializer

class MiniProjectViewSet(viewsets.ModelViewSet):
    serializer_class = MiniProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_trainer:
            return MiniProject.objects.all()
        return MiniProject.objects.filter(assigned_to=user)
        
    def perform_create(self, serializer):
        if not self.request.user.is_trainer:
            raise permissions.PermissionDenied("Only trainers can create projects.")
        serializer.save(assigned_by=self.request.user)
        
    def perform_update(self, serializer):
        if not self.get_object().assigned_to == self.request.user and not self.request.user.is_trainer:
            raise permissions.PermissionDenied("You can only update your own projects.")
        serializer.save()

    def perform_destroy(self, instance):
        if not self.request.user.is_trainer:
            raise permissions.PermissionDenied("Only trainers can delete projects.")
        instance.delete()