#!/usr/bin/env python3
"""
检查数据库中的商品数量
"""

import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_market.settings')
django.setup()

from marketplace.models import Product

print('检查数据库中的商品数量...')

# 总商品数量
total_products = Product.objects.count()
print(f'总商品数量: {total_products}')

# 可用商品数量
available_products = Product.objects.filter(status='available').count()
print(f'可用商品数量: {available_products}')

# 查看所有商品
if total_products > 0:
    print('\n所有商品:')
    for product in Product.objects.all():
        print(f'{product.id}: {product.title} - 状态: {product.status}')
else:
    print('\n数据库中没有商品')