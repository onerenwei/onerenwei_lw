#!/usr/bin/env python3
"""
为商品添加示例评价数据
"""

import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_market.settings')
django.setup()

from marketplace.models import Product, User, Rating
from django.utils import timezone
import random

print('开始添加示例评价数据...')

# 获取所有商品
products = Product.objects.all()
if not products:
    print('没有商品，无法添加评价')
    exit()

# 获取或创建用户
user, created = User.objects.get_or_create(
    username='reviewer',
    defaults={
        'email': 'reviewer@example.com',
        'password': 'Reviewer12345'
    }
)
if created:
    print('创建了评价用户: reviewer')
else:
    print('使用现有用户: reviewer')

# 评价内容模板
review_templates = [
    '商品质量很好，与描述一致，非常满意！',
    '卖家发货很快，商品状态良好，推荐购买。',
    '性价比很高，值得购买。',
    '商品有一些小瑕疵，但总体来说还是不错的。',
    '非常喜欢这个商品，会推荐给朋友。',
    '商品符合预期，卖家服务态度很好。',
    '收到商品后很满意，物流也很快。',
    '质量不错，价格合理，好评！',
    '商品状态比预期的要好，非常开心。',
    '卖家很专业，商品包装得很好。'
]

# 为每个商品添加2-3条评价
for product in products:
    # 随机生成2-3条评价
    review_count = random.randint(2, 3)
    
    for i in range(review_count):
        # 随机评分（4-5星）
        score = random.randint(4, 5)
        # 随机选择评价内容
        comment = random.choice(review_templates)
        
        # 创建评价
        rating, created = Rating.objects.get_or_create(
            user=user,
            product=product,
            defaults={
                'score': score,
                'comment': comment,
                'created_at': timezone.now()
            }
        )
        
        if created:
            print(f'为商品 {product.title} 添加了评价: {score}星 - {comment[:20]}...')
        else:
            print(f'商品 {product.title} 已有评价，跳过')

print('\n示例评价数据添加完成！')
print(f'共为 {products.count()} 个商品添加了评价')