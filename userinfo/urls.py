from django.urls import path
from . import views

urlpatterns = [
    path('trangchu/', views.trangchu, name='trangchu'),
   
    path('savebenhnhan/', views.savebenhnhan, name='savebenhnhan'),
    path('dangnhap/', views.dangnhap, name='dangnhap'),
    path('dangky/', views.dangky, name='dangky'),
    path('dieuduong_dashboard/', views.dieuduong_dashboard, name='dieuduong_dashboard'),
    path('bacsi_dashboard/', views.bacsi_dashboard, name='bacsi_dashboard'),
   path("dangxuat/", views.dangxuat, name="dangxuat"),
    ]