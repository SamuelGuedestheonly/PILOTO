from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('sobre/', views.sobre, name='sobre'),
    path('contato/', views.contato, name='entre_em_contato'),
    path('perfil/<str:usuario>/', views.perfil, name='perfil'),
    path('diasemana/<int:dia>/', views.diasemana, name='diasemana'),
]