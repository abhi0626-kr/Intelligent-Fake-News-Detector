# download_kaggle_data.py
import os
import zipfile
from kaggle.api.kaggle_api_extended import KaggleApi

def download_kaggle_dataset():
    # Initialize Kaggle API
    api = KaggleApi()
    api.authenticate()
    
    # Download dataset
    dataset = 'clmentbisaillon/fake-and-real-news-dataset'
    print("📥 Downloading dataset from Kaggle...")
    api.dataset_download_files(dataset, path='./', unzip=True)
    
    print("✅ Dataset downloaded successfully!")
    
    # Check what files were downloaded
    files = os.listdir('.')
    news_files = [f for f in files if f.endswith('.csv') and ('fake' in f.lower() or 'true' in f.lower() or 'real' in f.lower())]
    print(f"📄 Found news files: {news_files}")

if __name__ == "__main__":
    download_kaggle_dataset()