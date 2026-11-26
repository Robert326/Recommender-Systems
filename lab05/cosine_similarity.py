import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from bs4 import BeautifulSoup
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_FILE = Path(__file__).parent / "tesco_sample.json"
OUT_FILE = Path(__file__).parent / "similarity_matrix.csv"


def strip_html(html: str) -> str:
    """Elimina tag-urile HTML; separa blocurile cu spatiu."""
    return BeautifulSoup(html or "", "html.parser").get_text(separator=" ")


def preprocess(text: str) -> str:
    """lowercase + eliminare numere si caractere speciale"""
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def main():
    with open(DATA_FILE, encoding="utf-8") as f:
        products = json.load(f)

    df = pd.DataFrame(products)[["name", "brand", "description"]]
    df["text"] = df["description"].map(strip_html).map(preprocess)
    # produse fara text util nu pot fi comparate
    df = df[df["text"].str.len() > 0]
    # datasetul contine produse duplicate (acelasi nume) -> pastram prima aparitie
    df = df.drop_duplicates(subset="name").reset_index(drop=True)
    print(f"Produse cu descriere: {len(df)}")

    tfidf = TfidfVectorizer(stop_words="english")
    matrix = tfidf.fit_transform(df["text"])
    print(f"Dimensiune vocabular: {len(tfidf.vocabulary_)}")

    sim = cosine_similarity(matrix)
    pd.DataFrame(sim, index=df["name"], columns=df["name"]).to_csv(OUT_FILE, encoding="utf-8")
    print(f"Matrice de similaritate {sim.shape} salvata in {OUT_FILE.name}")

    # cea mai similara pereche (excludem diagonala si perechile identice ca text)
    upper = np.triu(sim, k=1)
    upper[upper > 0.999] = 0  # duplicate aproape exacte
    i, j = np.unravel_index(upper.argmax(), upper.shape)
    print("\nCea mai asemanatoare pereche")
    print(f"Scor: {sim[i, j]:.4f}")
    print(f"  A: {df['name'][i]}  ({df['brand'][i]})")
    print(f"  B: {df['name'][j]}  ({df['brand'][j]})")
    print(f"  Text A: {df['text'][i][:200]}")
    print(f"  Text B: {df['text'][j][:200]}")

    # top 5 perechi
    print("\nTop 5 perechi")
    flat = np.dstack(np.unravel_index(np.argsort(-upper.ravel())[:5], upper.shape))[0]
    for a, b in flat:
        print(f"{sim[a, b]:.4f} | {df['name'][a]}  <->  {df['name'][b]}")

    # recomandari pentru primul produs
    q = 0
    print(f"\nRecomandari pentru: {df['name'][q]}")
    for k in np.argsort(-sim[q])[1:6]:
        print(f"{sim[q, k]:.4f} | {df['name'][k]}")


if __name__ == "__main__":
    main()
