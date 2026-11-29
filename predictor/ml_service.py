"""
Machine Learning Service for House Price Prediction
Loads pre-trained model (pickle) and performs predictions without sklearn
"""

import pandas as pd
import numpy as np
import joblib
import pickle
import os
from django.conf import settings
from .models import PredictionRequest, PriceTrend
import logging

logger = logging.getLogger(__name__)

class HousePricePredictor:
    """Service class for house price prediction using a pre-trained model"""

    def __init__(self):
        self.model = None
        self.feature_columns = [
            'Year', 'bedrooms', 'bathrooms', 'sqft_living', 'sqft_lot', 
            'floors', 'waterfront', 'view', 'condition', 'grade', 
            'sqft_above', 'sqft_basement', 'yr_built', 'yr_renovated', 
            'lat', 'sqft_living15', 'sqft_lot15', 'is_renovated', 'total_room'
        ]
        self.model_path = os.path.join(settings.BASE_DIR, 'predictor', 'trained_model.pkl')
        self.load_model()

    def load_model(self):
        """Load trained model from pickle"""
        try:
            if os.path.exists(self.model_path):
                self.model = joblib.load(self.model_path)
                logger.info("Model loaded successfully.")
            else:
                raise FileNotFoundError(f"Model file not found at {self.model_path}")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            self.model = None

    def preprocess_data(self, df):
        """Preprocess data following original steps"""
        if 'price' in df.columns:
            df['price'] = df['price'].astype(str).str.replace(',', '').astype(float)

        if 'date' in df.columns:
            df['DateTime'] = pd.to_datetime(df['date'])
            df['Year'] = df['DateTime'].dt.year
            df['Month'] = df['DateTime'].dt.month

        df['is_renovated'] = (df['yr_renovated'] > 0).astype(int)
        df['total_room'] = df['bedrooms'] + df['bathrooms'].round(0).astype(int)

        df = df.dropna()
        df = df[df['bedrooms'] <= 10]

        return df

    def predict_price(self, prediction_request):
        """Return predicted house price"""
        if self.model is None:
            raise ValueError("Model is not loaded")

        features = self.prepare_features(prediction_request)
        log_price = self.model.predict([features])[0]
        predicted_price = np.exp(log_price)

        return predicted_price, log_price

    def prepare_features(self, prediction_request):
        """Convert Django model to ML feature array"""
        features = []

        for col in self.feature_columns:
            if col == 'Year':
                features.append(prediction_request.year)
            elif col == 'is_renovated':
                features.append(1 if prediction_request.yr_renovated > 0 else 0)
            elif col == 'total_room':
                features.append(prediction_request.bedrooms + int(prediction_request.bathrooms))
            elif col == 'waterfront':
                features.append(1 if prediction_request.waterfront else 0)
            else:
                features.append(getattr(prediction_request, col))

        return features

    def get_price_trends(self, years=5):
        """Generate demo price trend data"""
        try:
            trends = []
            base_price = 500000

            for year in range(2019, 2024):
                for month in range(1, 13):
                    seasonal_factor = 1 + 0.1 * np.sin(2 * np.pi * month / 12)
                    yearly_growth = 1.05 ** (year - 2019)

                    avg_price = base_price * yearly_growth * seasonal_factor

                    trends.append({
                        'year': year,
                        'month': month,
                        'average_price': avg_price,
                        'median_price': avg_price * 0.9,
                        'count': np.random.randint(50, 200)
                    })

            return trends

        except Exception as e:
            logger.error(f"Error generating trends: {e}")
            return []

# Global instance
predictor = HousePricePredictor()
