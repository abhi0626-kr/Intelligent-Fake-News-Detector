# fake_news_detector_improved.py
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb
from sklearn.metrics import accuracy_score, classification_report
import re
import string
import warnings
warnings.filterwarnings("ignore")

def wordopt(text):
    text = text.lower()
    text = re.sub(r'\[.*?\]', '', text)
    text = re.sub(r"\\W"," ",text) 
    text = re.sub(r'https?://\\S+|www\\.\\S+', '', text)
    text = re.sub(r'<.*?>+', '', text)
    text = re.sub(r'[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub(r'\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)    
    return text

def output_lable(n):
    return "Fake News" if n == 0 else "Not A Fake News"

def load_large_dataset():
    """Load the larger Kaggle dataset"""
    try:
        print("📂 Loading large dataset...")
        df_fake = pd.read_csv('./Fake.csv')
        df_true = pd.read_csv('./True.csv')
        
        print(f"✅ Fake news: {len(df_fake):,} articles")
        print(f"✅ Real news: {len(df_true):,} articles")
        
        # Add labels
        df_fake["class"] = 0
        df_true["class"] = 1
        
        # Combine datasets
        df = pd.concat([df_fake, df_true], ignore_index=True)
        df = df.sample(frac=1).reset_index(drop=True)  # Shuffle
        
        return df
    
    except FileNotFoundError:
        print("❌ Large dataset not found. Using sample data instead.")
        return create_sample_data()

def create_sample_data():
    """Fallback to sample data"""
    # ... (your existing sample data code) ...
    pass

def manual_testing(news, vectorization, models):
    testing_news = {"text":[news]}
    new_def_test = pd.DataFrame(testing_news)
    new_def_test["text"] = new_def_test["text"].apply(wordopt) 
    new_x_test = new_def_test["text"]
    new_xv_test = vectorization.transform(new_x_test)
    
    print(f"\n📰 News: '{news}'")
    for name, model in models.items():
        pred = model.predict(new_xv_test)
        confidence = np.max(model.predict_proba(new_xv_test))
        print(f"🔍 {name}: {output_lable(pred[0])} (confidence: {confidence:.2f})")

if __name__ == "__main__":
    print("🚀 Starting IMPROVED Fake News Detection System...")
    
    # Load larger dataset
    df = load_large_dataset()
    print(f"📊 Total training data: {len(df):,} articles")
    
    # Preprocess text
    print("🔧 Preprocessing text...")
    df["text"] = df["text"].apply(wordopt)
    
    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        df["text"], df["class"], test_size=0.2, random_state=42, stratify=df["class"]
    )
    
    # Improved vectorization
    print("🔠 Creating TF-IDF features...")
    vectorization = TfidfVectorizer(max_features=5000, stop_words='english', ngram_range=(1,2))
    xv_train = vectorization.fit_transform(X_train)
    xv_test = vectorization.transform(X_test)
    
    # Improved model training
    print("🤖 Training models with better parameters...")
    models = {
        'Logistic Regression': LogisticRegression(C=1.0, max_iter=1000),
        'Decision Tree': DecisionTreeClassifier(max_depth=20, min_samples_split=10),
        'Random Forest': RandomForestClassifier(n_estimators=100, max_depth=20, random_state=42),
        'XGBoost': xgb.XGBClassifier(max_depth=6, learning_rate=0.1, n_estimators=100)
    }
    
    for name, model in models.items():
        print(f"   Training {name}...")
        model.fit(xv_train, y_train)
    
    print("✅ All models trained successfully!")
    
    # Enhanced evaluation
    print("\n📊 Enhanced Model Performance:")
    for name, model in models.items():
        pred = model.predict(xv_test)
        acc = accuracy_score(y_test, pred)
        print(f"   {name}: {acc:.4f} ({acc*100:.2f}%)")
    
    # Interactive testing
    print("\n" + "="*60)
    print("🎯 IMPROVED FAKE NEWS DETECTOR - READY FOR TESTING")
    print("="*60)
    
    # Test with more diverse examples
    test_cases = [
        "Breaking: NASA discovers water on Mars in groundbreaking finding",
        "Celebrity spotted with alien creature in secret meeting",
        "Government announces new economic stimulus package",
        "Miracle pill cures all diseases instantly according to secret research",
        "Local university receives grant for climate change research"
    ]
    
    for news in test_cases:
        manual_testing(news, vectorization, models)
    
    # Interactive mode
    print("\n" + "="*60)
    print("💬 INTERACTIVE MODE - Enter your own news")
    print("="*60)
    
    while True:
        user_input = input("\nEnter news to check (or 'quit' to exit): ")
        if user_input.lower() == 'quit':
            break
        if user_input.strip():
            manual_testing(user_input, vectorization, models)
        else:
            print("Please enter some text!")