#from .generics import ProductListAPIView, ProductDetailAPIView, \
                      #CategoryListAPIView, CategoryDetailAPIView




from .fbv import products_list as ProductListAPIView, product_detail as ProductDetailAPIView


from .cbv import ProductListAPIView, ProductDetailAPIView


from .mixins import ProductListMixinView as ProductListAPIView, ProductDetailMixinView as ProductDetailAPIView


from .generics import ProductListAPIView, ProductDetailAPIView, CategoryListAPIView, CategoryDetailAPIView