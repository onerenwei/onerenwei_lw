from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Q, Count, Avg
from django.core.paginator import Paginator
from django.utils import timezone
from .models import User, Product, Category, Rating, ViewHistory, Favorite, Message, Cart, Order
from .forms import ProductForm, RatingForm, MessageForm, SearchForm, CustomUserCreationForm
from .recommendation import recommendation_engine

def get_recommendations(user_id, method='popular', n=8):
    """获取推荐商品"""
    if method == 'user_based':
        return recommendation_engine.user_based_recommend(user_id, n)
    elif method == 'item_based':
        return recommendation_engine.item_based_recommend(user_id, n)
    elif method == 'hybrid':
        return recommendation_engine.hybrid_recommend(user_id, n)
    elif method == 'trending':
        return recommendation_engine.trending_recommend(n)
    else:  # popular
        return recommendation_engine.popular_recommend(n)

def home(request):
    if request.user.is_authenticated:
        recommendations = get_recommendations(request.user.id, method='hybrid', n=8)
        trending = get_recommendations(request.user.id, method='trending', n=8)
    else:
        recommendations = Product.objects.filter(status='available').order_by('-created_at')[:8]
        trending = Product.objects.filter(status='available').annotate(
            view_count=Count('view_histories')
        ).order_by('-view_count')[:8]
    
    categories = Category.objects.all()
    
    context = {
        'recommendations': recommendations,
        'trending': trending,
        'categories': categories,
    }
    return render(request, 'home.html', context)

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'redirect_url': '/',
                    'message': '登录成功！'
                })
            return redirect('home')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': False,
                    'message': '用户名或密码错误'
                })
            messages.error(request, '用户名或密码错误')
    
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    messages.success(request, '您已成功退出登录')
    return redirect('login')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '注册成功！欢迎加入校园二手交易平台')
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'register.html', {'form': form})

def product_list(request):
    products = Product.objects.filter(status='available')
    
    search_form = SearchForm(request.GET)
    if search_form.is_valid():
        query = search_form.cleaned_data.get('query')
        category = search_form.cleaned_data.get('category')
        min_price = search_form.cleaned_data.get('min_price')
        max_price = search_form.cleaned_data.get('max_price')
        
        if query:
            products = products.filter(
                Q(title__icontains=query) | Q(description__icontains=query)
            )
        
        if category:
            products = products.filter(category=category)
        
        if min_price:
            products = products.filter(price__gte=min_price)
        
        if max_price:
            products = products.filter(price__lte=max_price)
    
    # 处理排序
    sort = request.GET.get('sort')
    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    else:
        products = products.order_by('-created_at')
    
    # 处理成色过滤
    condition = request.GET.get('condition')
    if condition:
        products = products.filter(condition=condition)
    
    products = products.select_related('seller', 'category')
    
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = Category.objects.all()
    
    context = {
        'page_obj': page_obj,
        'search_form': search_form,
        'categories': categories,
    }
    return render(request, 'product_list.html', context)

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.user.is_authenticated:
        ViewHistory.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={'view_time': timezone.now()}
        )
        product.views += 1
        product.save()
    
    related_products = get_recommendations(request.user.id if request.user.is_authenticated else None, 
                                          method='content_based', n=4)
    
    if not related_products:
        related_products = Product.objects.filter(
            category=product.category,
            status='available'
        ).exclude(id=product.id)[:4]
    
    ratings = product.ratings.all()
    avg_rating = ratings.aggregate(Avg('score'))['score__avg'] or 0
    
    is_favorited = False
    if request.user.is_authenticated:
        is_favorited = Favorite.objects.filter(
            user=request.user,
            product=product
        ).exists()
    
    rating_form = RatingForm()
    message_form = MessageForm()
    
    context = {
        'product': product,
        'related_products': related_products,
        'ratings': ratings,
        'avg_rating': avg_rating,
        'is_favorited': is_favorited,
        'rating_form': rating_form,
        'message_form': message_form,
    }
    return render(request, 'product_detail.html', context)

@login_required
def create_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            messages.success(request, '商品发布成功！')
            return redirect('product_detail', product_id=product.id)
    else:
        form = ProductForm()
    
    categories = Category.objects.all()
    context = {
        'form': form,
        'categories': categories,
    }
    return render(request, 'create_product.html', context)

@login_required
def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id, seller=request.user)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, '商品更新成功！')
            return redirect('product_detail', product_id=product.id)
    else:
        form = ProductForm(instance=product)
    
    context = {'form': form, 'product': product}
    return render(request, 'edit_product.html', context)

@login_required
def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id, seller=request.user)
    
    if request.method == 'POST':
        product.delete()
        messages.success(request, '商品已删除')
        return redirect('my_products')
    
    return render(request, 'delete_product.html', {'product': product})

@login_required
def my_products(request):
    products = Product.objects.filter(seller=request.user).order_by('-created_at')
    
    paginator = Paginator(products, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {'page_obj': page_obj}
    return render(request, 'my_products.html', context)

@login_required
def favorites(request):
    favorites = Favorite.objects.filter(user=request.user).select_related('product').order_by('-created_at')
    
    paginator = Paginator(favorites, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {'page_obj': page_obj}
    return render(request, 'favorites.html', context)

@login_required
@require_POST
def add_favorite(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    favorite, created = Favorite.objects.get_or_create(
        user=request.user,
        product=product
    )
    
    if created:
        return JsonResponse({'success': True, 'message': '已添加到收藏'})
    else:
        return JsonResponse({'success': False, 'message': '已经收藏过了'})

@login_required
@require_POST
def remove_favorite(request, product_id):
    favorite = get_object_or_404(Favorite, user=request.user, product_id=product_id)
    favorite.delete()
    return JsonResponse({'success': True, 'message': '已取消收藏'})

@login_required
def rate_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        form = RatingForm(request.POST)
        if form.is_valid():
            rating, created = Rating.objects.update_or_create(
                user=request.user,
                product=product,
                defaults={
                    'score': form.cleaned_data['score'],
                    'comment': form.cleaned_data['comment']
                }
            )
            messages.success(request, '评价提交成功！')
            return redirect('product_detail', product_id=product.id)
    
    return redirect('product_detail', product_id=product.id)

@login_required
def send_message(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.receiver = product.seller
            message.product = product
            message.save()
            messages.success(request, '消息发送成功！')
            return redirect('product_detail', product_id=product.id)
    
    return redirect('product_detail', product_id=product.id)

@login_required
def messages_view(request):
    received_messages = Message.objects.filter(
        receiver=request.user
    ).select_related('sender', 'product').order_by('-created_at')
    
    sent_messages = Message.objects.filter(
        sender=request.user
    ).select_related('receiver', 'product').order_by('-created_at')
    
    context = {
        'received_messages': received_messages,
        'sent_messages': sent_messages,
    }
    return render(request, 'messages.html', context)

@login_required
def mark_message_read(request, message_id):
    message = get_object_or_404(Message, id=message_id, receiver=request.user)
    message.is_read = True
    message.save()
    return JsonResponse({'success': True})

@login_required
def profile(request):
    user_products = Product.objects.filter(seller=request.user).count()
    user_favorites = Favorite.objects.filter(user=request.user).count()
    user_ratings = Rating.objects.filter(user=request.user).count()
    
    context = {
        'user_products': user_products,
        'user_favorites': user_favorites,
        'user_ratings': user_ratings,
    }
    return render(request, 'profile.html', context)

def category_products(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    products = Product.objects.filter(category=category, status='available').order_by('-created_at')
    
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'category': category,
        'page_obj': page_obj,
    }
    return render(request, 'category_products.html', context)

@login_required
def add_to_cart(request, product_id):
    """添加商品到购物车"""
    product = get_object_or_404(Product, id=product_id, status='available')
    
    # 检查商品是否是用户自己的
    if product.seller == request.user:
        messages.error(request, '不能添加自己的商品到购物车')
        return redirect('product_detail', product_id=product_id)
    
    # 检查购物车中是否已有该商品
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )
    
    if not created:
        messages.error(request, '商品已在购物车中')
        return redirect('product_detail', product_id=product_id)
    
    messages.success(request, '商品已添加到购物车')
    return redirect('product_detail', product_id=product_id)

@login_required
def remove_from_cart(request, product_id):
    """从购物车移除商品"""
    try:
        cart_item = Cart.objects.get(user=request.user, product_id=product_id)
        cart_item.delete()
        return JsonResponse({'success': True, 'message': '商品已从购物车移除'})
    except Cart.DoesNotExist:
        return JsonResponse({'success': False, 'message': '商品不在购物车中'})

@login_required
def cart(request):
    """查看购物车"""
    cart_items = Cart.objects.filter(user=request.user).select_related('product', 'product__seller')
    total_price = sum(item.product.price * item.quantity for item in cart_items)
    
    context = {
        'cart_items': cart_items,
        'total_price': total_price,
        'categories': Category.objects.all(),
    }
    
    return render(request, 'cart.html', context)

@login_required
def checkout(request, product_id):
    """结算商品"""
    product = get_object_or_404(Product, id=product_id, status='available')
    
    # 检查商品是否是用户自己的
    if product.seller == request.user:
        messages.error(request, '不能购买自己的商品')
        return redirect('product_detail', product_id=product_id)
    
    # 创建订单
    order = Order.objects.create(
        user=request.user,
        product=product,
        quantity=1,
        total_price=product.price,
        status='pending'
    )
    
    # 更新商品状态
    product.status = 'reserved'
    product.save()
    
    messages.success(request, '订单创建成功！')
    return redirect('order_detail', order_id=order.id)

@login_required
def order_detail(request, order_id):
    """查看订单详情"""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    context = {
        'order': order,
        'categories': Category.objects.all(),
    }
    
    return render(request, 'order_detail.html', context)

@login_required
@require_POST
def cancel_order(request, order_id):
    """取消订单"""
    order = get_object_or_404(Order, id=order_id, user=request.user, status='pending')
    
    # 更新订单状态
    order.status = 'cancelled'
    order.save()
    
    # 更新商品状态
    order.product.status = 'available'
    order.product.save()
    
    messages.success(request, '订单已取消')
    return redirect('order_detail', order_id=order_id)

@login_required
@require_POST
def confirm_receipt(request, order_id):
    """确认收货"""
    order = get_object_or_404(Order, id=order_id, user=request.user, status='pending')
    
    # 更新订单状态
    order.status = 'completed'
    order.save()
    
    # 更新商品状态
    order.product.status = 'sold'
    order.product.save()
    
    messages.success(request, '收货确认成功')
    return redirect('order_detail', order_id=order_id)

@login_required
def orders(request):
    """查看订单历史"""
    user_orders = Order.objects.filter(user=request.user).select_related('product', 'product__seller').order_by('-created_at')
    
    context = {
        'orders': user_orders,
        'categories': Category.objects.all(),
    }
    
    return render(request, 'orders.html', context)