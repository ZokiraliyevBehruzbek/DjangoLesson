from rest_framework import serializers

from movies.models import Movie


# class MovieSerializer(serializers.ModelSerializer):
#     """
#     Serializer for the Movie model.
#     """

#     class Meta:
#         model = Movie
#         fields = '__all__'  # Serialize all fields of the Movie model
class MovieSerializer(serializers.ModelSerializer):
    id = serializers.CharField(source='pk', read_only=True)
    media = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = ['id', 'title', 'media', 'description']

    def get_media(self, obj):
        media_list = []
        if obj.image:
            media_list.append(obj.image.url)
        if obj.video:
            media_list.append(obj.video.url)
        return media_list
