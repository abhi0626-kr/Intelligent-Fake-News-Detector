# test_imports.py
try:
    import pandas as pd
    print("✅ pandas imported successfully")
except ImportError:
    print("❌ pandas not installed")

try:
    import seaborn as sns
    print("✅ seaborn imported successfully") 
except ImportError:
    print("❌ seaborn not installed")

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    print("✅ scikit-learn imported successfully")
except ImportError:
    print("❌ scikit-learn not installed")

try:
    import xgboost as xgb
    print("✅ xgboost imported successfully")
except ImportError:
    print("❌ xgboost not installed")

print("\n🎯 All imports checked!")