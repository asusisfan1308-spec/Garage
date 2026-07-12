from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('page/',include('page.urls')),
    path('auth/',include('accounts.urls')),
    path('', include('car.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

