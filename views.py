from rest_framework import viewsets
from api.models import Produit
from api.serializer import ProduitSerializer
from rest_framework.permissions import IsAuthenticated

class ProduitViewSet(viewsets.ModelViewSet):
    queryset = Produit.objects.all()
    serializer_class = ProduitSerializer
    permission_classes = [IsAuthenticated]
