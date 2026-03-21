-- SQL Analytics: Identify high-risk market signals and daily sentiment trends

SELECT 
    date,
    ticker,
    COUNT(*) as total_articles,
    ROUND(AVG(vader_compound)::numeric, 2) as avg_sentiment,
    SUM(risk_signal) as high_risk_flags
FROM 
    news_sentiment
GROUP BY 
    date, 
    ticker
HAVING 
    SUM(risk_signal) > 0 -- Only show days where a high-risk signal was detected
ORDER BY 
    high_risk_flags DESC, 
    date DESC;