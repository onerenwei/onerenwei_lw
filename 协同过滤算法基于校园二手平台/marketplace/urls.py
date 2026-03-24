from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),
    path('products/', views.product_list, name='product_list'),
    path('products/<int:product_id>/', views.product_detail, name='product_detail'),
    path('products/create/', views.create_product, name='create_product'),
    path('products/<int:product_id>/edit/', views.edit_product, name='edit_product'),
    path('products/<int:product_id>/delete/', views.delete_product, name='delete_product'),
    path('my-products/', views.my_products, name='my_products'),
    path('favorites/', views.favorites, name='favorites'),
    path('favorites/<int:product_id>/add/', views.add_favorite, name='add_favorite'),
    path('favorites/<int:product_id>/remove/', views.remove_favorite, name='remove_favorite'),
    path('products/<int:product_id>/rate/', views.rate_product, name='rate_product'),
    path('products/<int:product_id>/message/', views.send_message, name='send_message'),
    path('messages/', views.messages_view, name='messages'),
    path('messages/<int:message_id>/read/', views.mark_message_read, name='mark_message_read'),
    path('profile/', views.profile, name='profile'),
    path('categories/<int:category_id>/', views.category_products, name='category_products'),
    
    # 购物车相关
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('cart/', views.cart, name='cart'),
    
    # 订单相关
    path('checkout/<int:product_id>/', views.checkout, name='checkout'),
    path('orders/', views.orders, name='orders'),
    path('orders/<int:order_id>/', views.order_detail, name='order_detail'),
    path('orders/<int:order_id>/cancel/', views.cancel_order, name='cancel_order'),
    path('orders/<int:order_id>/confirm/', views.confirm_receipt, name='confirm_receipt'),
]