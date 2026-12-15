from rest_framework import serializers

from drfapp.models import Movie


# Reusable validator passed directly to a serializer field (e.g., validators=[validate_name])
def validate_name(value):
    # Reject names shorter than two characters
    if len(value) < 2:
        raise serializers.ValidationError("Name is too short!")
    return value


class MovieSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(validators=[validate_name])
    desc = serializers.CharField()
    isActive = serializers.BooleanField()

    def create(self, validated_data):
        return Movie.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.name = validated_data.get("name", instance.name)
        instance.desc = validated_data.get("desc", instance.desc)
        instance.isActive = validated_data.get("isActive", instance.isActive)
        instance.save()
        return instance

    # Object-level validation runs after field-level and custom field validators pass
    def validate(self, data):
        # Ensure name and description do not contain identical text
        if data["name"] == data["desc"]:
            raise serializers.ValidationError(
                "Title And Description Should Not Be Same"
            )
        return data

    # field-level hook (DRF automatically calls validate_<field_name> during validation);
    # def validate_name(self, value):
    #     if len(value) < 2:
    #         raise serializers.ValidationError("Name is too short!")
    #     return value
