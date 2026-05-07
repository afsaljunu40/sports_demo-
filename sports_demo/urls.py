"""
URL configuration for sports_demo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from items import views as item_views
from turfs import views as turf_views
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),

    # ITEMS
    path('', item_views.items_page, name='items'),
    path('items/', item_views.items_page, name='items'),
    path('add-to-cart/<int:item_id>/', item_views.add_to_cart, name='add_to_cart'),
    path('cart/', item_views.cart_page, name='cart_page'),
    path('clear-cart/', item_views.clear_cart),
    path('checkout/', item_views.checkout_page),


    # TURFS
    path('turfs/', turf_views.turf_list, name='turf_list'),
path('book-turf/<int:turf_id>/',turf_views.book_turf, name='book_turf'),

]