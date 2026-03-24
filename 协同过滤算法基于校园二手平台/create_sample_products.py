#!/usr/bin/env python3
"""
创建示例商品数据
"""

from marketplace.models import Product, Category, User
from django.utils import timezone

# 创建分类
categories = ['书籍教材', '电子设备', '交通工具', '生活用品', '服装鞋帽', '游戏娱乐']
for cat_name in categories:
    Category.objects.get_or_create(name=cat_name)
    print(f'创建分类: {cat_name}')

# 获取或创建默认用户
user = User.objects.first()
if not user:
    user = User.objects.create_user(
        username='admin',
        password='Admin12345',
        email='admin@example.com'
    )
    print('创建默认用户: admin')
else:
    print(f'使用现有用户: {user.username}')

# 创建示例商品
products = [
    {
        'title': 'iPhone 13 Pro Max',
        'price': 4500,
        'condition': 'like_new',
        'category': '电子设备',
        'location': '计算机学院',
        'description': '九成新，无划痕，配件齐全'
    },
    {
        'title': 'MacBook Air M1',
        'price': 5200,
        'condition': 'like_new',
        'category': '电子设备',
        'location': '软件学院',
        'description': '九成新，性能良好，电池健康度95%'
    },
    {
        'title': '高等数学教材全套',
        'price': 80,
        'condition': 'good',
        'category': '书籍教材',
        'location': '理学院',
        'description': '八成新，无笔记，适合新生使用'
    },
    {
        'title': '山地自行车',
        'price': 380,
        'condition': 'fair',
        'category': '交通工具',
        'location': '体育学院',
        'description': '七成新，功能正常，适合校园通勤'
    },
    {
        'title': 'AirPods Pro',
        'price': 800,
        'condition': 'like_new',
        'category': '电子设备',
        'location': '音乐学院',
        'description': '九成新，带充电盒，音质良好'
    },
    {
        'title': '佳能相机',
        'price': 2800,
        'condition': 'good',
        'category': '电子设备',
        'location': '艺术学院',
        'description': '八成新，功能正常，附带存储卡'
    },
    {
        'title': 'Switch游戏机',
        'price': 1500,
        'condition': 'like_new',
        'category': '游戏娱乐',
        'location': '游戏学院',
        'description': '九成新，附带两个手柄和马里奥游戏'
    },
    {
        'title': '台灯护眼灯',
        'price': 50,
        'condition': 'like_new',
        'category': '生活用品',
        'location': '文学院',
        'description': '九成新，可调节亮度，适合学习使用'
    },
    {
        'title': 'Apple Watch Series 7',
        'price': 1200,
        'condition': 'like_new',
        'category': '电子设备',
        'location': '计算机学院',
        'description': '九成新，运动款，功能齐全'
    },
    {
        'title': 'Python编程从入门到精通',
        'price': 30,
        'condition': 'good',
        'category': '书籍教材',
        'location': '软件学院',
        'description': '八成新，有少量笔记，适合初学者'
    },
    {
        'title': '民谣吉他',
        'price': 600,
        'condition': 'fair',
        'category': '游戏娱乐',
        'location': '音乐学院',
        'description': '七成新，音质良好，附带琴包'
    },
    {
        'title': 'NBA篮球',
        'price': 120,
        'condition': 'good',
        'category': '游戏娱乐',
        'location': '体育学院',
        'description': '八成新，品牌篮球，手感良好'
    },
    {
        'title': 'LED小夜灯',
        'price': 20,
        'condition': 'like_new',
        'category': '生活用品',
        'location': '文学院',
        'description': '九成新，可调节亮度，USB充电'
    },
    {
        'title': 'iPad Air 4',
        'price': 2500,
        'condition': 'like_new',
        'category': '电子设备',
        'location': '艺术学院',
        'description': '九成新，10.9英寸，WiFi版'
    },
    {
        'title': '羽绒服',
        'price': 200,
        'condition': 'good',
        'category': '服装鞋帽',
        'location': '服装学院',
        'description': '八成新，保暖性好，适合冬季'
    },
    {
        'title': '激光打印机',
        'price': 800,
        'condition': 'fair',
        'category': '电子设备',
        'location': '计算机学院',
        'description': '七成新，打印效果良好，附带墨盒'
    }
]

# 批量创建商品
for i, product_data in enumerate(products, 1):
    category = Category.objects.get(name=product_data['category'])
    product = Product.objects.create(
        title=product_data['title'],
        price=product_data['price'],
        condition=product_data['condition'],
        category=category,
        seller=user,
        location=product_data['location'],
        description=product_data['description'],
        status='available',
        created_at=timezone.now()
    )
    print(f'创建商品 {i}/{len(products)}: {product.title}')

print('\n示例商品创建完成！')
print(f'共创建了 {len(products)} 个商品')