"""
Vercel entry point for PixelShop Flask app.
Vercel requires the app to be importable from api/index.py
"""
import sys
import os

# Add project root to path so all imports work
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Set environment for production
os.environ.setdefault('FLASK_ENV', 'production')

# Use /tmp for SQLite on Vercel (ephemeral but works for demos)
if not os.environ.get('DATABASE_URL'):
    os.environ['DATABASE_URL'] = 'sqlite:////tmp/pixelshop.db'

from app import create_app

app = create_app('production')

# Seed the DB on first cold start if empty
def seed_if_empty():
    with app.app_context():
        from models import User
        try:
            if User.query.count() == 0:
                # Import and run seed
                import importlib.util
                root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
                spec = importlib.util.spec_from_file_location(
                    "seed_data", os.path.join(root, "seed_data.py")
                )
                seed = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(seed)
        except Exception as e:
            print(f"Seed warning: {e}")

seed_if_empty()

# Vercel needs the app as a WSGI handler
# The variable must be named 'app'
