from rest_framework import serializers

from drfapp.models import Movie


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        # fields = "__all__" # For All Entire Filed
        # fields = ["id", "name", "desc"]  # For Specific Filed
        # exclude = ["id"] For a Specific Vaalue You Do Not Wat

    # Object-level validation runs after field-level and custom field validators pass
    def validate(self, data):
        # Ensure name and description do not contain identical text
        if data["name"] == data["desc"]:
            raise serializers.ValidationError(
                "Title And Description Should Not Be Same"
            )
        return data

    # field-level hook (DRF automatically calls validate_<field_name> during validation);
    def validate_name(self, value):
        if len(value) < 2:
            raise serializers.ValidationError("Name is too short!")
        return value
