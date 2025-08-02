from django.urls import path
from main.views import index, product_detail, ProductCreateView
urlpatterns = [
    path('', index, name='index'),
    path('product/<int:id>/', product_detail, name='product_detail'),
    path("create/", ProductCreateView.as_view(), name='create'),

]

