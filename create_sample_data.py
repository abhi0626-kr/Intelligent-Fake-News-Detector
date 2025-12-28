# create_sample_data.py
import pandas as pd

# Create sample fake news data
fake_data = {
    'title': [
        'Breaking: Aliens Land in New York City!',
        'Celebrity Spotted with Secret Twin',
        'Government Hiding Truth About Cancer Cure',
        'New Study Proves Earth is Flat',
        'Vaccines Contain Microchips for Tracking'
    ],
    'text': [
        'In an unbelievable turn of events, extraterrestrial beings have landed in Times Square. Witnesses report seeing strange lights and unusual creatures.',
        'Famous actor was seen with their identical twin that the public never knew about. The twin has been living in secret for years.',
        'Medical researchers have discovered a simple cure for cancer, but pharmaceutical companies are suppressing it to maintain profits.',
        'Recent scientific evidence conclusively proves that the Earth is flat, despite what NASA claims. The round Earth theory is a hoax.',
        'New research reveals that COVID-19 vaccines contain microscopic tracking devices that allow governments to monitor citizens.'
    ],
    'subject': ['UFO', 'Celebrity', 'Health', 'Science', 'Conspiracy'],
    'date': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04', '2024-01-05']
}

# Create sample real news data
true_data = {
    'title': [
        'Scientists Discover New Renewable Energy Source',
        'Local Community Raises Funds for School Renovation',
        'Economic Growth Exceeds Expectations This Quarter',
        'New Public Park Opens in Downtown Area',
        'Researchers Develop More Efficient Solar Panels'
    ],
    'text': [
        'Researchers at MIT have developed a new method for harnessing solar energy that could revolutionize renewable power generation.',
        'Residents of Springfield successfully raised $50,000 for much-needed renovations at the local elementary school.',
        'The national economy grew by 3.2% this quarter, exceeding economist predictions and indicating strong economic recovery.',
        'City officials cut the ribbon on a new 10-acre public park featuring playgrounds, walking trails, and community gardens.',
        'Engineering team creates solar panels with 40% higher efficiency using new nanotechnology materials.'
    ],
    'subject': ['Science', 'Community', 'Economy', 'Local News', 'Technology'],
    'date': ['2024-01-01', '2024-01-02', '2024-01-03', '2024-01-04', '2024-01-05']
}

# Add this to your create_sample_data.py for better training
more_fake_news = [
    "Politician involved in secret scandal with foreign agents",
    "Fake election results being circulated on social media", 
    "Celebrity death hoax spreads rapidly online",
    "Government planning to ban popular social media platform",
    "False medical claims about miracle cures going viral"
]

more_real_news = [
    "Government announces new infrastructure development plan",
    "Educational institution receives funding for research programs",
    "Economic indicators show positive growth trends this quarter",
    "Public transportation system undergoes scheduled maintenance",
    "Community organization hosts annual charity event"
]

# Create DataFrames
df_fake = pd.DataFrame(fake_data)
df_true = pd.DataFrame(true_data)

# Save to CSV files
df_fake.to_csv('Fake.csv', index=False)
df_true.to_csv('True.csv', index=False)

print("✅ Sample datasets created successfully!")
print(f"📄 Fake.csv: {len(df_fake)} articles")
print(f"📄 True.csv: {len(df_true)} articles")
print("\n🎯 You can now run the fake news detector!")