#!/usr/bin/env python3
"""
生成测试账户
"""

import os
import django

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_market.settings')
django.setup()

from marketplace.models import User

print('开始创建测试账户...')

# 测试账户列表
test_accounts = [
    {'username': 'testuser1', 'email': 'test1@example.com', 'password': 'Test12345', 'is_superuser': False},
    {'username': 'testuser2', 'email': 'test2@example.com', 'password': 'Test12345', 'is_superuser': False},
    {'username': 'seller1', 'email': 'seller1@example.com', 'password': 'Seller12345', 'is_superuser': False},
    {'username': 'seller2', 'email': 'seller2@example.com', 'password': 'Seller12345', 'is_superuser': False},
    {'username': 'admin', 'email': 'admin@example.com', 'password': 'Admin12345', 'is_superuser': True},
]

# 创建测试账户
for account in test_accounts:
    user, created = User.objects.get_or_create(
        username=account['username'],
        defaults={
            'email': account['email'],
            'is_superuser': account['is_superuser']
        }
    )
    
    if created:
        # 设置密码
        user.set_password(account['password'])
        user.save()
        print(f'创建了测试账户: {account["username"]} - 密码: {account["password"]}')
    else:
        # 更新密码
        user.set_password(account['password'])
        user.save()
        print(f'更新了测试账户: {account["username"]} - 密码: {account["password"]}')

print('\n测试账户创建完成！')
print('\n测试账户列表:')
for account in test_accounts:
    print(f'用户名: {account["username"]} | 密码: {account["password"]} | 邮箱: {account["email"]}')
