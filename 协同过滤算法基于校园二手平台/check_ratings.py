#!/usr/bin/env python3
"""
检查商品评价数量
"""

import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_market.settings')
django.setup()

from marketplace.models import Product, Rating

print('检查商品评价数量...')

# 获取所有商品
products = Product.objects.all()
total_ratings = 0

for product in products:
    rating_count = Rating.objects.filter(product=product).count()
    print(f'{product.title}: {rating_count} 条评价')
    total_ratings += rating_count

print(f'\n总计: {total_ratings} 条评价')
print(f'平均每个商品: {total_ratings / len(products):.1f} 条评价')