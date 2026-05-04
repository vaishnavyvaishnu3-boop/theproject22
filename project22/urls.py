from django.urls import path
from . import views

urlpatterns = [
    path('',views.register_view,name='register'),
    path('login/',views.login_view,name='login'),
    path('product/',views.Product_view,name='product'),
    path('list/',views.product_list,name='product_list'),
    path('update/<int:id>/',views.product_update,name='product_update'),
    path('delete/<int:id>/',views.product_delete,name='product_delete'),
 ]