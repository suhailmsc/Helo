from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from profiles import views

urlpatterns = [
    path('', views.create, name='create'),
    path('profile/<int:pk>/', views.detail, name='detail'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
