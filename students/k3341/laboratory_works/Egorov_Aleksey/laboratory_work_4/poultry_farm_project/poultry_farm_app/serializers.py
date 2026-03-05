from rest_framework import serializers
from djoser.serializers import UserSerializer as DjoserUserSerializer
from django.contrib.auth.models import Group

class UserSerializer(DjoserUserSerializer):
    role = serializers.SerializerMethodField()

    class Meta(DjoserUserSerializer.Meta):
        fields = DjoserUserSerializer.Meta.fields + ('role',)

    def get_role(self, obj):
        # Определите роль пользователя (например, по группам)
        if obj.groups.filter(name='director').exists():
            return 'director'
        return 'employee'