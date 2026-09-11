from rest_framework import generics
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Mapping
from .serializers import MappingSerializer


class MappingListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = MappingSerializer

    def get_queryset(self):
        return Mapping.objects.filter(
            patient__created_by=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save()


class MappingPatientView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, patient_id):
        mappings = Mapping.objects.filter(
            patient_id=patient_id,
            patient__created_by=request.user
        )

        serializer = MappingSerializer(
            mappings,
            many=True,
            context={"request": request}
        )

        return Response(serializer.data)

    def delete(self, request, patient_id):
        try:
            mapping = Mapping.objects.get(
                id=patient_id,
                patient__created_by=request.user
            )
        except Mapping.DoesNotExist:
            return Response(
                {"detail": "Mapping not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        mapping.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )