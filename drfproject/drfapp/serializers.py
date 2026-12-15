from rest_framework import serializers

from drfapp.models import StreamPlatform, WatchList


class WatchListSerializer(serializers.ModelSerializer):

    class Meta:
        model = WatchList
        fields = "__all__"


class StreamPlatformSerializer(serializers.ModelSerializer):

    #  This is Retur An a Entire Data
    # watchlist = WatchListSerializer(many=True, read_only=True)

    # If You Want Only String Related Data You Need
    # watchlist = serializers.StringRelatedField(many=True)

    # If You Want Only String Related Data You Need
    # watchlist = serializers.PrimaryKeyRelatedField(many=True, read_only=True)

    watchlist = serializers.HyperlinkedRelatedField(
        many=True,
        read_only=True,
        view_name="movie-details",
    )

    class Meta:
        model = StreamPlatform
        fields = "__all__"
