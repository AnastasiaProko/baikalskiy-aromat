from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Категория")
    class Meta:
        verbose_name_plural = "Категории"
    def __str__(self):
        return self.name

class Dish(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название")
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    composition = models.TextField(verbose_name="Состав")
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='dishes/', null=True, blank=True)
    def __str__(self):
        return self.name
