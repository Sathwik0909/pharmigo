from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MedicineViewSet, search_page, admin_crud_page

router = DefaultRouter()
router.register(r'medicines', MedicineViewSet, basename='medicine')

urlpatterns = [
    path('api/', include(router.urls)),
    path('search/', search_page, name='search-page'),
    path('admin-crud/', admin_crud_page, name='admin-crud-page'),
]