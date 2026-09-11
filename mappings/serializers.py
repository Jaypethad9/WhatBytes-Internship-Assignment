from rest_framework import serializers

from .models import Mapping


class MappingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Mapping
        fields = [
            "id",
            "patient",
            "doctor",
            "assigned_at",
        ]
        read_only_fields = [
            "id",
            "assigned_at",
        ]

    def validate(self, data):
        patient = data.get("patient")
        doctor = data.get("doctor")

        request = self.context.get("request")

        if request and patient.created_by != request.user:
            raise serializers.ValidationError(
                "You can only create mappings for your own patients."
            )

        if Mapping.objects.filter(
            patient=patient,
            doctor=doctor
        ).exists():
            raise serializers.ValidationError(
                "This doctor is already assigned to this patient."
            )

        return data