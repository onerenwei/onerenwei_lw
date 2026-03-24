#!/usr/bin/env python3
"""
为商品添加大量示例评价数据（创建更多用户）
"""

import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_market.settings')
django.setup()

from marketplace.models import Product, User, Rating
from django.utils import timezone
import random

print('开始添加大量示例评价数据...')

# 获取所有商品
products = Product.objects.all()
if not products:
    print('没有商品，无法添加评价')
    exit()

# 创建更多评价用户（每个商品需要40个用户）
reviewers = []
for i in range(100):  # 创建100个用户
    user, created = User.objects.get_or_create(
        username=f'reviewer{i}',
        defaults={
            'email': f'reviewer{i}@example.com',
            'password': 'Reviewer12345'
        }
    )
    reviewers.append(user)
    if created and i % 10 == 0:
        print(f'创建了评价用户: reviewer{i}')

# 评价内容模板 - 更多多样化的评价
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
    '卖家很专业，商品包装得很好。',
    '使用了一段时间，感觉质量不错，推荐。',
    '物流速度很快，商品包装完好。',
    '卖家服务态度很好，有问题及时回复。',
    '商品外观很漂亮，功能正常。',
    '价格比实体店便宜很多，质量却一样好。',
    '收到商品后立即使用，效果很好。',
    '商品细节处理得很到位，值得购买。',
    '卖家很贴心，送了小礼物。',
    '商品和图片描述一致，没有失望。',
    '第一次购买，体验很好，下次还会光顾。',
    '商品性价比高，物超所值。',
    '包装很精美，送礼也很合适。',
    '商品质量超出预期，非常满意。',
    '卖家发货速度快，服务态度好。',
    '商品功能齐全，使用方便。',
    '颜色和图片一致，没有色差。',
    '商品材质很好，做工精细。',
    '物流速度快，包装完好。',
    '卖家很专业，解答问题很耐心。',
    '商品使用效果很好，值得推荐。',
    '价格合理，质量不错。',
    '商品收到后没有损坏，包装很严实。',
    '卖家服务态度很好，有问必答。',
    '商品功能符合描述，使用体验良好。',
    '性价比高，值得购买。',
    '商品外观时尚，质量可靠。',
    '物流速度快，服务态度好。',
    '商品使用起来很方便，功能强大。',
    '卖家包装很用心，商品没有损坏。',
    '商品质量很好，与描述一致。',
    '价格实惠，质量不错。',
    '商品收到后很满意，符合预期。',
    '卖家服务态度很好，值得信赖。',
    '商品功能齐全，使用效果好。',
    '物流速度快，包装完好。',
    '商品质量超出预期，非常满意。',
    '价格合理，性价比高。',
    '商品外观漂亮，质量可靠。',
    '卖家服务态度很好，有问必答。',
    '商品使用起来很方便，功能强大。',
    '包装很精美，送礼也很合适。'
]

# 为每个商品添加20-40条评价
total_ratings = 0
for product in products:
    # 随机生成20-40条评价
    review_count = random.randint(20, 40)
    current_count = Rating.objects.filter(product=product).count()
    needed_count = review_count - current_count
    
    if needed_count <= 0:
        print(f'商品 {product.title} 已有 {current_count} 条评价，不需要添加')
        continue
    
    print(f'为商品 {product.title} 添加 {needed_count} 条评价（目标：{review_count}条）')
    
    # 为当前商品选择不同的用户
    product_reviewers = random.sample(reviewers, needed_count)
    
    for i, user in enumerate(product_reviewers):
        # 随机评分（3-5星）
        score = random.randint(3, 5)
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
            total_ratings += 1
            if i % 5 == 0:  # 每5条评价打印一次
                print(f'  已添加 {i+1}/{needed_count} 条评价')
        else:
            # 如果评价已存在，重新选择用户
            continue

print('\n大量示例评价数据添加完成！')
print(f'共为 {products.count()} 个商品添加了 {total_ratings} 条评价')