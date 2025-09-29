from rest_framework import serializers
from gamelist.models import Games

class GameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Games
        fields = "__all__"