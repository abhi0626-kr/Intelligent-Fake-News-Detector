# import pandas as pd
# import numpy as np
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.linear_model import LogisticRegression
# from sklearn.tree import DecisionTreeClassifier
# from sklearn.ensemble import RandomForestClassifier
# import xgboost as xgb
# import re
# import string

# def wordopt(text):
#     text = text.lower()
#     text = re.sub('\[.*?\]', '', text)
#     text = re.sub("\\\\W"," ",text) 
#     text = re.sub('https?://\\S+|www\\.\\S+', '', text)
#     text = re.sub('<.*?>+', '', text)
#     text = re.sub('[%s]' % re.escape(string.punctuation), '', text)
#     text = re.sub('\\n', '', text)
#     text = re.sub('\\w*\\d\\w*', '', text)    
#     return text

# def output_lable(n):
#     if n == 0:
#         return "Fake News"
#     elif n == 1:
#         return "Not A Fake News"

# def manual_testing(news):
#     testing_news = {"text":[news]}
#     new_def_test = pd.DataFrame(testing_news)
#     new_def_test["text"] = new_def_test["text"].apply(wordopt) 
#     new_x_test = new_def_test["text"]
#     new_xv_test = vectorization.transform(new_x_test)
#     pred_LR = LR.predict(new_xv_test)
#     pred_DT = DT.predict(new_xv_test)
#     pred_RFC = RFC.predict(new_xv_test)
#     pred_xgb = xg.predict(new_xv_test)

#     print(f"\nLogistic Regression Prediction: {output_lable(pred_LR[0])}")
#     print(f"Decision Tree Prediction: {output_lable(pred_DT[0])}")
#     print(f"Random Forest Prediction: {output_lable(pred_RFC[0])}")
#     print(f"XGBoost Prediction: {output_lable(pred_xgb[0])}")

# # Initialize models (you'll need to train them with real data later)
# vectorization = TfidfVectorizer()
# LR = LogisticRegression()
# DT = DecisionTreeClassifier()
# RFC = RandomForestClassifier()
# xg = xgb.XGBClassifier()

# print("✅ Function defined successfully! Remember to train models before testing.")







# # ... all your other code above ...

# if __name__ == "__main__":
#     # First train all your models (copy from the notebook)
#     print("Training models...")
    
#     # Add your model training code here from the notebook:
#     # - Data loading and preprocessing
#     # - Train/test split  
#     # - Vectorization
#     # - Model training (LR.fit(), DT.fit(), etc.)
    
#     # AFTER models are trained, then test:
#     print("\n" + "="*50)
#     print("TESTING THE FAKE NEWS DETECTOR")
#     print("="*50)
    
#     # Test with sample news
#     test_news = "The president announced new economic policies today"
#     print(f"Testing with: '{test_news}'")
#     manual_testing(test_news)
    
#     # Test with another example
#     print("\n" + "-"*50)
#     test_news2 = "Breaking: Scientists discover amazing breakthrough"
#     print(f"Testing with: '{test_news2}'")
#     manual_testing(test_news2)















# fake_news_detector_simple.py
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb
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

def create_sample_data():
    """Create sample training data"""
    fake_news = [
        "Aliens have landed in New York City and taken over government buildings",
        "Celebrity secret twin revealed after years of hiding from public",
        "Government hiding cancer cure to protect pharmaceutical profits",
        "New evidence proves Earth is flat and NASA has been lying",
        "Vaccines contain microchips for tracking citizens movements",
        "Secret society controls world governments from behind scenes",
        "Moon landing was completely faked in Hollywood studio",
        "New miracle diet lets you lose 50 pounds in one week"
    ]
    
    real_news = [
        "Scientists discover new renewable energy source with high efficiency",
        "Local community raises funds for school renovation projects",
        "Economic growth exceeds expectations according to latest reports",
        "New public park opens with facilities for children and families",
        "Researchers develop more efficient solar panel technology",
        "City council approves new infrastructure improvement plan",
        "University researchers make breakthrough in medical treatment",
        "Local business expands creating new job opportunities"
    ]
    
    # Create DataFrame
    fake_df = pd.DataFrame({'text': fake_news, 'class': 0})
    real_df = pd.DataFrame({'text': real_news, 'class': 1})
    return pd.concat([fake_df, real_df], ignore_index=True)

def manual_testing(news, vectorization, models):
    testing_news = {"text":[news]}
    new_def_test = pd.DataFrame(testing_news)
    new_def_test["text"] = new_def_test["text"].apply(wordopt) 
    new_x_test = new_def_test["text"]
    new_xv_test = vectorization.transform(new_x_test)
    
    results = {}
    for name, model in models.items():
        pred = model.predict(new_xv_test)
        results[name] = output_lable(pred[0])
    
    print(f"\n📰 News: '{news}'")
    for name, result in results.items():
        print(f"🔍 {name}: {result}")

if __name__ == "__main__":
    print("🚀 Starting Fake News Detection System...")
    
    # Create sample data
    print("📊 Creating training data...")
    df = create_sample_data()
    print(f"✅ Training data: {len(df)} articles ({sum(df['class']==0)} fake, {sum(df['class']==1)} real)")
    
    # Preprocess text
    print("🔧 Preprocessing text...")
    df["text"] = df["text"].apply(wordopt)
    
    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(df["text"], df["class"], test_size=0.3, random_state=42)
    
    # Vectorization
    print("🔠 Creating features...")
    vectorization = TfidfVectorizer()
    xv_train = vectorization.fit_transform(X_train)
    
    # Model training
    print("🤖 Training models...")
    models = {
        'Logistic Regression': LogisticRegression(),
        'Decision Tree': DecisionTreeClassifier(),
        'Random Forest': RandomForestClassifier(),
        'XGBoost': xgb.XGBClassifier()
    }
    
    for name, model in models.items():
        print(f"   Training {name}...")
        model.fit(xv_train, y_train)
    
    print("✅ All models trained successfully!")
    
    # Interactive testing
    print("\n" + "="*60)
    print("🎯 FAKE NEWS DETECTOR - READY FOR TESTING")
    print("="*60)
    
    test_cases = [
        "Aliens have taken over the white house",
        "Scientists discover new energy source",
        "Secret government program controls weather",
        "New study shows benefits of exercise"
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