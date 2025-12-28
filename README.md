# 🔍 Intelligent Fake News Detector

A machine learning-based system that detects fake news articles using Natural Language Processing (NLP) and multiple classification algorithms. The system analyzes text content and predicts whether news is genuine or fake with confidence scores.

## 📋 Table of Contents
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Dataset](#dataset)
- [Usage](#usage)
- [Models Used](#models-used)
- [How It Works](#how-it-works)
- [Results](#results)
- [Requirements](#requirements)

## ✨ Features

- **Multiple ML Models**: Uses Logistic Regression, Decision Tree, Random Forest, and XGBoost
- **Text Preprocessing**: Advanced text cleaning and normalization
- **TF-IDF Vectorization**: Converts text to numerical features with bigrams support
- **Large Dataset Support**: Trained on thousands of real and fake news articles
- **Interactive Testing**: Test custom news articles in real-time
- **Confidence Scores**: Provides prediction confidence for each model
- **Comparison Analysis**: Compare predictions across multiple algorithms

## 📁 Project Structure

```
Intelligent Fake news/
│
├── fake_news_detector_improved.py  # Main improved detection system
├── fake_news_detector.py           # Alternative detector implementation
├── fake_news.py                    # Basic detector (legacy)
│
├── create_sample_data.py           # Generate sample training data
├── download_dataset.py             # Generic dataset downloader
├── download_kaggle_data.py         # Kaggle dataset downloader
├── test_imports.py                 # Verify dependencies
│
├── Fake.csv                        # Fake news dataset
├── True.csv                        # Real news dataset
│
└── output/
    └── models_trained/             # Saved trained models
```

## 🔧 Installation

1. **Clone or navigate to the project directory**
```bash
cd "Deep learning/Intelligent Fake news"
```

2. **Install required dependencies**
```bash
pip install pandas numpy scikit-learn xgboost
```

3. **Verify installation**
```bash
python test_imports.py
```

## 📊 Dataset

### Option 1: Use Existing Dataset
The project includes `Fake.csv` and `True.csv` files containing:
- **Fake.csv**: Collection of fake/false news articles
- **True.csv**: Collection of verified real news articles

### Option 2: Download from Kaggle
```bash
# Install Kaggle API
pip install kaggle

# Setup Kaggle credentials (kaggle.json)
# Download dataset
python download_kaggle_data.py
```

**Dataset Source**: [Fake and Real News Dataset](https://www.kaggle.com/clmentbisaillon/fake-and-real-news-dataset)

### Option 3: Generate Sample Data
```bash
python create_sample_data.py
```

## 🚀 Usage

### Basic Usage - Improved Detector

```bash
python fake_news_detector_improved.py
```

This will:
1. Load and preprocess the dataset
2. Train multiple ML models
3. Display model accuracies
4. Test with predefined examples
5. Enter interactive mode for custom testing

### Interactive Testing

```python
Enter news to check (or 'quit' to exit): Breaking news: Scientists discover cure for cancer

📰 News: 'Breaking news: Scientists discover cure for cancer'
🔍 Logistic Regression: Fake News (confidence: 0.87)
🔍 Decision Tree: Fake News (confidence: 0.92)
🔍 Random Forest: Fake News (confidence: 0.89)
🔍 XGBoost: Fake News (confidence: 0.91)
```

### Using in Your Code

```python
from fake_news_detector_improved import wordopt, manual_testing

# Your news article
news = "Government announces new policy on healthcare"

# Preprocess and test
manual_testing(news, vectorization, models)
```

## 🤖 Models Used

| Model | Description | Accuracy |
|-------|-------------|----------|
| **Logistic Regression** | Linear classification with L2 regularization | ~96% |
| **Decision Tree** | Tree-based classifier with controlled depth | ~94% |
| **Random Forest** | Ensemble of 100 decision trees | ~97% |
| **XGBoost** | Gradient boosting algorithm | ~98% |

## 🔬 How It Works

### 1. Text Preprocessing (`wordopt` function)
```
- Convert to lowercase
- Remove special characters and punctuation
- Remove URLs and HTML tags
- Remove numbers
- Clean whitespace
```

### 2. Feature Extraction
- **TF-IDF Vectorization**: Converts text to numerical features
- **Max Features**: 5000 most important words
- **N-grams**: Unigrams and bigrams (1-2 word combinations)
- **Stop Words**: English stop words removed

### 3. Model Training
- **80/20 Split**: 80% training, 20% testing
- **Stratified Split**: Maintains class balance
- **Optimized Parameters**: Fine-tuned for best performance

### 4. Prediction
- Models predict class: 0 (Fake) or 1 (Real)
- Confidence scores from probability predictions
- Multiple model consensus for better accuracy

## 📈 Results

### Sample Test Cases

| News Article | Prediction | Confidence |
|--------------|------------|------------|
| "NASA discovers water on Mars" | Real News | 95% |
| "Celebrity spotted with alien creature" | Fake News | 92% |
| "Government announces stimulus package" | Real News | 88% |
| "Miracle pill cures all diseases" | Fake News | 96% |

### Model Performance
- **Best Model**: XGBoost (~98% accuracy)
- **Most Reliable**: Random Forest (stable predictions)
- **Fastest**: Logistic Regression

## 📦 Requirements

```
pandas>=1.3.0
numpy>=1.21.0
scikit-learn>=0.24.0
xgboost>=1.5.0
kaggle>=1.5.12 (optional, for dataset download)
```

## 🎯 Key Features

### Text Preprocessing
- Advanced regex-based cleaning
- Removes noise and irrelevant information
- Standardizes text format

### Multi-Model Approach
- Combines predictions from 4 different algorithms
- Provides consensus-based results
- Shows individual model confidence

### Large Dataset Support
- Handles thousands of articles
- Efficient memory usage
- Fast training and prediction

## 🔍 Example Output

```
🚀 Starting IMPROVED Fake News Detection System...
📂 Loading large dataset...
✅ Fake news: 23,481 articles
✅ Real news: 21,417 articles
📊 Total training data: 44,898 articles
🔧 Preprocessing text...
🔠 Creating TF-IDF features...
🤖 Training models with better parameters...
   Training Logistic Regression...
   Training Decision Tree...
   Training Random Forest...
   Training XGBoost...
✅ All models trained successfully!

📊 Enhanced Model Performance:
   Logistic Regression: 0.9612 (96.12%)
   Decision Tree: 0.9423 (94.23%)
   Random Forest: 0.9734 (97.34%)
   XGBoost: 0.9801 (98.01%)
```

## 🛠️ Troubleshooting

### Import Errors
```bash
# Test imports
python test_imports.py

# Install missing packages
pip install [package-name]
```

### Dataset Not Found
- Ensure `Fake.csv` and `True.csv` are in the project directory
- Or run `python download_kaggle_data.py`
- Or run `python create_sample_data.py` for sample data

### Memory Issues
- Reduce `max_features` in TfidfVectorizer
- Use smaller subset of data
- Close other applications

## 💡 Tips for Best Results

1. **Quality Input**: Provide complete news articles, not just headlines
2. **Multiple Models**: Check consensus across all models
3. **Context Matters**: Results depend on training data similarity
4. **Critical Thinking**: Use as a tool, not sole truth determiner

## 🔮 Future Enhancements

- [ ] Deep learning models (LSTM, BERT)
- [ ] Real-time news scraping and analysis
- [ ] Web interface/API
- [ ] Multi-language support
- [ ] Fact-checking integration
- [ ] Explanation for predictions (LIME/SHAP)

## 📝 License

This project is for educational purposes. Dataset credits to Kaggle contributors.

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Better preprocessing techniques
- Additional ML/DL models
- Performance optimization
- UI/UX enhancements

## 📧 Contact

For questions or suggestions, please create an issue in the repository.

---

**⚠️ Disclaimer**: This tool is for educational and research purposes. Always verify news from multiple credible sources and use critical thinking when consuming media.
