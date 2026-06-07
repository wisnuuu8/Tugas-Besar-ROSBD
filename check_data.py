import pandas as pd
import pickle

df = pd.read_csv("tokopedia_clean.csv")

with open("tokopedia_embeddings.pkl", "rb") as f:
    embeddings = pickle.load(f)

print("Jumlah review :", len(df))
print("Jumlah embedding :", len(embeddings))