from django.views.generic import ListView, DetailView, CreateView, UpdateView
from .models import Dish, Category
from django.urls import reverse_lazy

class DishListView(ListView):
    model = Dish
    template_name = 'prokofeva/dish_list.html'
    context_object_name = 'dishes'

class DishDetailView(DetailView):
    model = Dish
    template_name = 'prokofeva/dish_detail.html'

class DishCreateView(CreateView):
    model = Dish
    template_name = 'prokofeva/dish_form.html'
    fields = ['name', 'category', 'composition', 'price']
    success_url = reverse_lazy('dish_list')

class DishUpdateView(UpdateView):
    model = Dish
    template_name = 'prokofeva/dish_form.html'
    fields = ['name', 'category', 'composition', 'price']
    success_url = reverse_lazy('dish_list')