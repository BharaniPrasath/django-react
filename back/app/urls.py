from django.urls import path

from . import views_login
from . import views_seller
from . import views_addproduct


urlpatterns = [
    # --- Login
    path('signup/',views_login.signup),
    path('login/',views_login.login),
    path('logout/',views_login.logout),
    
    # --- Seller
    path('seller_signup/',views_seller.seller_signup),
    path('seller_login/',views_seller.seller_login),
    path('seller_logout/',views_seller.seller_logout),
    
    # Mobile Product
    path('addProduct/',views_addproduct.mobileProduct),
    path('getProduct/',views_addproduct.getProduct),
    path('getProductbyID/<int:id>/',views_addproduct.getProductByID),
    
]
