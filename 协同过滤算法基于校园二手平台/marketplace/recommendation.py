# import pandas as pd
# import numpy as np
# from sklearn.metrics.pairwise import cosine_similarity
from .models import User, Product, Rating, ViewHistory, Favorite
from django.db.models import Avg

class RecommendationEngine:
    def __init__(self):
        pass
    
    def _build_user_item_matrix(self):
        # 由于依赖问题，暂时返回空数据
        return [], [], []
    
    def user_based_recommend(self, user_id, n=8):
        """基于用户的协同过滤推荐"""
        # 由于依赖问题，暂时返回热门推荐
        return self.popular_recommend(n)
    
    def item_based_recommend(self, user_id, n=8):
        """基于物品的协同过滤推荐"""
        # 由于依赖问题，暂时返回热门推荐
        return self.popular_recommend(n)
    
    def hybrid_recommend(self, user_id, n=8):
        """混合推荐（用户基于 + 物品基于）"""
        # 由于依赖问题，暂时返回热门推荐
        return self.popular_recommend(n)
    
    def popular_recommend(self, n=8):
        """热门商品推荐"""
        # 基于浏览次数、收藏数和评分
        products = Product.objects.filter(status='available')
        
        if not products.exists():
            return []
        
        # 计算综合得分
        product_scores = []
        for product in products:
            score = product.views * 0.3
            score += product.favorites.count() * 0.5
            avg_score = product.ratings.aggregate(avg_score=Avg('score'))['avg_score'] or 0
            score += avg_score * 0.2
            product_scores.append((score, product))
        
        # 排序并返回
        product_scores.sort(reverse=True, key=lambda x: x[0])
        top_products = [p[1] for p in product_scores[:n]]
        
        return top_products
    
    def trending_recommend(self, n=8):
        """趋势商品推荐（近期热门）"""
        # 基于最近7天的浏览和收藏
        from django.utils import timezone
        seven_days_ago = timezone.now() - timezone.timedelta(days=7)
        
        products = Product.objects.filter(status='available', created_at__gte=seven_days_ago)
        
        # 计算趋势得分
        product_scores = []
        for product in products:
            score = product.views * 0.4
            score += product.favorites.filter(created_at__gte=seven_days_ago).count() * 0.6
            product_scores.append((score, product))
        
        # 排序并返回
        product_scores.sort(reverse=True, key=lambda x: x[0])
        top_products = [p[1] for p in product_scores[:n]]
        
        # 如果不足，补充热门商品
        if len(top_products) < n:
            popular = self.popular_recommend(n - len(top_products))
            top_products.extend(popular)
        
        return top_products

# 全局推荐引擎实例
recommendation_engine = RecommendationEngine()