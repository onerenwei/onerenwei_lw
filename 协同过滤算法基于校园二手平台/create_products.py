#!/usr/bin/env python3
"""
创建示例商品数据
"""

import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_market.settings')
django.setup()

from marketplace.models import Product, Category, User
from django.utils import timezone

print('开始创建示例商品数据...')

# 创建分类
print('创建分类...')
categories = ['电子设备', '书籍教材', '交通工具', '生活用品']
for cat_name in categories:
    Category.objects.get_or_create(name=cat_name)
    print(f'  - {cat_name}')

# 获取或创建默认用户
print('\n获取或创建用户...')
user = User.objects.first()
if not user:
    user = User.objects.create_user(
        username='admin',
        password='Admin12345',
        email='admin@example.com'
    )
    print('  - 创建默认用户: admin')
else:
    print(f'  - 使用现有用户: {user.username}')

# 创建示例商品
print('\n创建示例商品...')

# 商品1
Product.objects.create(
    title='iPhone 13 Pro Max',
    price=4500,
    condition='like_new',
    category=Category.objects.get(name='电子设备'),
    seller=user,
    location='计算机学院',
    description='九成新，无划痕，配件齐全',
    status='available',
    created_at=timezone.now()
)
print('  - iPhone 13 Pro Max')

# 商品2
Product.objects.create(
    title='MacBook Air M1',
    price=5200,
    condition='like_new',
    category=Category.objects.get(name='电子设备'),
    seller=user,
    location='软件学院',
    description='九成新，性能良好，电池健康度95%',
    status='available',
    created_at=timezone.now()
)
print('  - MacBook Air M1')

# 商品3
Product.objects.create(
    title='高等数学教材全套',
    price=80,
    condition='good',
    category=Category.objects.get(name='书籍教材'),
    seller=user,
    location='理学院',
    description='八成新，无笔记，适合新生使用',
    status='available',
    created_at=timezone.now()
)
print('  - 高等数学教材全套')

# 商品4
Product.objects.create(
    title='山地自行车',
    price=380,
    condition='fair',
    category=Category.objects.get(name='交通工具'),
    seller=user,
    location='体育学院',
    description='七成新，功能正常，适合校园通勤',
    status='available',
    created_at=timezone.now()
)
print('  - 山地自行车')

# 商品5
Product.objects.create(
    title='AirPods Pro',
    price=800,
    condition='like_new',
    category=Category.objects.get(name='电子设备'),
    seller=user,
    location='音乐学院',
    description='九成新，带充电盒，音质良好',
    status='available',
    created_at=timezone.now()
)
print('  - AirPods Pro')

# 商品6
Product.objects.create(
    title='佳能相机',
    price=2800,
    condition='good',
    category=Category.objects.get(name='电子设备'),
    seller=user,
    location='艺术学院',
    description='八成新，功能正常，附带存储卡',
    status='available',
    created_at=timezone.now()
)
print('  - 佳能相机')

# 商品7
Product.objects.create(
    title='Switch游戏机',
    price=1500,
    condition='like_new',
    category=Category.objects.get(name='电子设备'),
    seller=user,
    location='游戏学院',
    description='九成新，附带两个手柄和马里奥游戏',
    status='available',
    created_at=timezone.now()
)
print('  - Switch游戏机')

# 商品8
Product.objects.create(
    title='台灯护眼灯',
    price=50,
    condition='like_new',
    category=Category.objects.get(name='生活用品'),
    seller=user,
    location='文学院',
    description='九成新，可调节亮度，适合学习使用',
    status='available',
    created_at=timezone.now()
)
print('  - 台灯护眼灯')

print('\n示例商品创建完成！')
print(f'共创建了 {Product.objects.count()} 个商品')