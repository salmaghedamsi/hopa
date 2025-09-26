from datetime import datetime, timedelta
from sqlalchemy import func, and_
from app.models import Transaction, Product, MarketInsight, db
from flask import current_app
import pandas as pd

class MarketAnalyticsService:
    
    @staticmethod
    def get_date_range(time_range):
        """Calculate date range based on time period"""
        now = datetime.utcnow()
        if time_range == 'daily':
            return now - timedelta(days=1)
        elif time_range == 'weekly':
            return now - timedelta(weeks=1)
        elif time_range == 'monthly':
            return now - timedelta(days=30)
        else:
            return now - timedelta(days=7)
    
    def calculate_trending_crops(self, region=None, time_range='weekly'):
        """Calculate trending crops based on transaction data"""
        try:
            start_date = self.get_date_range(time_range)
            
            # Query for current period data
            query = db.session.query(
                Product.category,
                Product.region,
                func.sum(Transaction.quantity).label('total_sales'),
                func.avg(Transaction.unit_price).label('avg_price'),
                func.count(Transaction.id).label('transaction_count')
            ).join(Transaction.product
            ).filter(
                Transaction.transaction_date >= start_date,
                Transaction.status == 'completed'
            )
            
            if region:
                query = query.filter(Product.region == region)
            
            current_data = query.group_by(Product.category, Product.region).all()
            
            # Calculate trending scores
            insights = []
            for item in current_data:
                trending_score = self.calculate_trending_score(item)
                
                insight_data = {
                    'crop_type': item.category,
                    'region': item.region,
                    'average_price': round(float(item.avg_price), 2),
                    'demand_score': int(item.total_sales),
                    'sales_volume': int(item.total_sales),
                    'price_change_percentage': 0.0,  # À implémenter avec données historiques
                    'demand_change_percentage': 0.0,  # À implémenter avec données historiques
                    'trending_score': round(trending_score, 2),
                    'time_range': time_range
                }
                insights.append(insight_data)
            
            # Trier par score trending
            insights.sort(key=lambda x: x['trending_score'], reverse=True)
            return insights
            
        except Exception as e:
            current_app.logger.error(f"Error calculating trending crops: {str(e)}")
            return []
    
    def calculate_trending_score(self, item):
        """Calculate a composite trending score"""
        # Score basé sur le volume des ventes et le nombre de transactions
        sales_score = min(item.total_sales / 100, 10)  # Normaliser le score
        transaction_score = min(item.transaction_count * 2, 10)
        
        return (sales_score * 0.6) + (transaction_score * 0.4)
    
    def get_historical_data(self, crop_type, region=None, days=30):
        """Get historical price and demand data"""
        try:
            end_date = datetime.utcnow()
            start_date = end_date - timedelta(days=days)
            
            query = db.session.query(
                func.date(Transaction.transaction_date).label('date'),
                func.avg(Transaction.unit_price).label('avg_price'),
                func.sum(Transaction.quantity).label('total_quantity')
            ).join(Transaction.product
            ).filter(
                and_(
                    Transaction.transaction_date >= start_date,
                    Transaction.transaction_date <= end_date
                ),
                Product.category == crop_type,
                Transaction.status == 'completed'
            )
            
            if region:
                query = query.filter(Product.region == region)
            
            historical_data = query.group_by(
                func.date(Transaction.transaction_date)
            ).order_by('date').all()
            
            return [
                {
                    'date': row.date.isoformat(),
                    'average_price': float(row.avg_price) if row.avg_price else 0,
                    'sales_volume': row.total_quantity or 0
                }
                for row in historical_data
            ]
            
        except Exception as e:
            current_app.logger.error(f"Error fetching historical data: {str(e)}")
            return []