
import os

class Config:
    DEBUG = True
    # CRITICAL: This is a high-entropy secret for HistoryGuard to find
    STRIPE_KEY = "sk_live_51MzPqLAlzaSyD_RandomHighEntropySecretKey123"
    DB_URI = "sqlite:///app.db"
