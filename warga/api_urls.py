from django.urls import path, include
from .views import PengaduanListAPIView, PengaduanDetailAPIView, WargaViewset
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r'warga', WargaViewset, basename='warga')

urlpatterns =[
    # path('warga/', WargaListAPIView.as_view(), name='api-warga-list'),
    # path('warga/<int:pk>/', WargaDetailAPIView.as_view(), name='api-warga-detail'),
    path('pengaduan/', PengaduanListAPIView.as_view(), name='api-pengaduan-list'),
    path('pengaduan/<int:pk>/', PengaduanDetailAPIView.as_view(), name='api-pengaduan-detail'),
    path('', include(router.urls))
]