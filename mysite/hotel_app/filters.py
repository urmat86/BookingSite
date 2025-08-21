from .models import Room
from django_filters import FilterSet

class ProductFilter(FilterSet):
    class Meta:
        model=Room
        fields={
           'price':['gt','lt']
        }