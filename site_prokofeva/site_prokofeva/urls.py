from django.contrib import admin
from django.urls import path, include
from django.conf import settings # Добавить это
from django.conf.urls.static import static # И это
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('prokofeva.urls')), # Это подключает маршруты твоего приложения
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)