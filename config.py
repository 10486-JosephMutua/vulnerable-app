
import os

class Config:
    DEBUG = True
    # TODO: Load from env
    STRIPE_KEY = os.getenv("STRIPE_KEY", "default")
    DB_URI = "sqlite:///app.db"
