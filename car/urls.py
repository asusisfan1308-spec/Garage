from django.urls import path
from car  import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', views.get_car, name='car-list'),
    path('create/', views.create_car, name='create-car'),
    path('update/<str:slug>/', views.update_car, name='update-car'),
    path('delete/<int:pk>/', views.delete_car, name='delete-car'),
    path('detail/<int:pk>/', views.get_cars, name='detail-cars'),

    path("car/<int:pk>/like/", views.like_car, name="like_car"),
    path("car/profile/", views.profile, name="profile_like"),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)