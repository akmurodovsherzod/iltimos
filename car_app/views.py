from django.shortcuts import render
from .models import Car
from .serializers import CarSerializer
from rest_framework import generics
# Create your views here.


from rest_framework import generics
from .models import Telephone
from .serializers import TelephoneSerializer

class TelephoneDetailDelete(generics.RetrieveDestroyAPIView):
    queryset = Telephone.objects.all()
    serializer_class = TelephoneSerializer
