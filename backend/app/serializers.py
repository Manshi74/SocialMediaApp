from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):

    username = serializers.CharField(
        source='user.username'
    )

    class Meta:
        model = Post

        fields = [
            'id',
            'username',
            'content',
            'created_at'
        ]