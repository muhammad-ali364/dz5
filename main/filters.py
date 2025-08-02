import django_filters

from main.models import Product

class ProductFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr="icontains", label="Называние")
    # price_gte = django_filters.NumberFilter(field_name="price", lookup_expr='gte',label="цена от")
    # price_lte = django_filters.NumberFilter(field_name="price",lookup_expr='lte',label= "цена до")
class Mate:
    model = Product
    fields = ['tetle','price__gte','price__lte']    
