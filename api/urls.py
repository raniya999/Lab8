#from django.urls import path
#from .views import product_list, product_detail, category_list, category_detail, category_products

#urlpatterns = [
    #path('products/', product_list),
    #path('products/<int:id>/', product_detail),
    #path('categories/', category_list),
    #path('categories/<int:id>/', category_detail),
    #path('categories/<int:id>/products/', category_products),]


#from django.urls import path
#from api.views.fbv import products_list, product_detail

#urlpatterns = [

    #path('products/', products_list),
    #path('products/<int:product_id>/', product_detail),
#]

#from django.urls import path
#from api.views.cbv import ProductListAPIView, ProductDetailAPIView

#urlpatterns = [
    #path('products/', ProductListAPIView.as_view()),
    #path('products/<int:product_id>/', ProductDetailAPIView.as_view()),
#]

#from api.views.cbv import ProductListAPIView, ProductDetailAPIView
from django.urls import path
from api.views.mixins import ProductListMixinView, ProductDetailMixinView

urlpatterns = [
    path('products/', ProductListMixinView.as_view()),
    path('products/<int:product_id>/', ProductDetailMixinView.as_view()),
]