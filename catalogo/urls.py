from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('videojuego/<int:id>/', views.detalle_videojuego, name='detalle'),    
    path('categoria/<int:id>/', views.categoria_view, name='categoria'),      
]  