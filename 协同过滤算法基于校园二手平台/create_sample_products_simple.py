#!/usr/bin/env python3
"""
创建示例商品数据（简化版）
"""

from marketplace.models import Product, Category, User
from django.utils import timezone

# 创建分类
Category.objects.get_or_create(name='电子设备')
Category.objects.get_or_create(name='书籍教材')
Category.objects.get_or_create(name='交通工具')
Category.objects.get_or_create(name='生活用品')

# 获取或创建默认用户
user = User.objects.first()
if not user:
    user = User.objects.create_user(username='admin', password='Admin12345', email='admin@example.com')

# 创建示例商品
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

print('示例商品创建完成！')