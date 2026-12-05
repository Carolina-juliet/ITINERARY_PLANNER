import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def recommend_values(destination, preference, budget):
    data=pd.read_csv("data/attractions.csv")
    data=data[data["destination"].str.lower()==destination.lower()].copy()
    data=data[data["entry_cost_inr"]<=budget].copy()
    if data.empty:
        print("No recommendations matches")
        return
    data["features"]=(
        data["category"].fillna("")+" "+data["tags"].fillna("")
    )
    vectorizer=TfidfVectorizer()
    recommendated_values=vectorizer.fit_transform(data["features"])
    user_preference=" ".join(preference)
    user_values=vectorizer.transform([user_preference])
    recommendation=cosine_similarity(recommendated_values, user_values).flatten()
    data["match_score"]=recommendation*100
    result=data.sort_values(by="match_score", ascending=False)
    return result

