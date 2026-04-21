from django.urls import path
from . import views

urlpatterns = [
    path('', views.DishListView.as_view(), name='dish_list'),
    path('dish/<int:pk>/', views.DishDetailView.as_view(), name='dish_detail'),
    path('dish/add/', views.DishCreateView.as_view(), name='dish_add'),
    path('dish/<int:pk>/edit/', views.DishUpdateView.as_view(), name='dish_edit'),
]