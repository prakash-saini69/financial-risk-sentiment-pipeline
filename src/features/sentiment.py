from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Initialize VADER once so it is ready to go
analyzer = SentimentIntensityAnalyzer()

def compute_sentiment(df, text_col='News_Headline'):
    """Calculates VADER sentiment and flags high-risk market signals."""
    
    # Calculate the compound score
    df['vader_compound'] = df[text_col].apply(lambda x: analyzer.polarity_scores(str(x))['compound'])
    
    # Generate risk signal (1 if highly negative, 0 otherwise)
    df['risk_signal'] = (df['vader_compound'] < -0.5).astype(int)
    
    return df