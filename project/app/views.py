from django.shortcuts import render
from rest_framework import viewsets
from .models import Meal,Ingredient
from .serializers import MealSerializer,IngredientSerializer

# Create your views here.
class MealViewSet(viewsets.ModelViewSet):
    queryset=Meal.objects.all()
    serializer_class=MealSerializer
class IngredientViewSet(viewsets.ModelViewSet):
    queryset=Ingredient.objects.all()
    serializer_class=IngredientSerializer
def home(request):
    return render(request, 'index.html')

