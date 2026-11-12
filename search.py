import ast 
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer 

model = SentenceTransformer("all-MiniLM-L6-v2")

# Recipes 
recipes = pd.read_csv("data/RAW_recipes.csv")
recipes = recipes.dropna(subset=["name", "ingredients", "tags"])
recipes = recipes.drop_duplicates(subset="name")
recipes = recipes.sample(10000, random_state=42).reset_index(drop=True)

# Remove tags that add noise 
noise = {"time-to-make", "course" "preparation", "main-ingredient",
         "cuisine", "occasion", "dietary"}

def clean_list(text, skip=()):
    return ", ".join(x for x in ast.literal_eval(text) if x not in skip) 

recipes["ingredients_clean"] = recipes["ingredients"].apply(clean_list) 
recipes["tags_clean"] = recipes["tags"].apply(lambda t: clean_list(t, noise))
recipes["text"] = (
    recipes["name"] + ". Ingredients: " + recipes["ingredients_clean"] + ". Tags: " + recipes["tags_clean"]
)

# Songs 
songs = pd.read_csv("data/dataset.csv")
songs = songs.dropna(subset=["track_name", "artists", "track_genre"])
songs = songs.drop_duplicates(subset=["track_name", "artists"])
songs = songs.sample(10000, random_state=42).reset_index(drop=True)

def describe(row):
    energy = ("high energy" if row["energy"] > 0.66
              else "mellow" if row["energy"] < 0.33 else "moderate energy")

    mood = ("happy" if row["valence"] > 0.66
            else "moody" if row["valence"] < 0.33 else "balanced mood")

    return f"{row['track_genre']} song, {energy}, {mood}"

songs["text"] = songs.apply(describe, axis=1)

# Embed and save 
print("Embedding recipes...")
recipe_emb = model.encode(recipes["text"].tolist(), normalize_embeddings=True, show_progress_bar=True)

print("Embedding songs...")
song_emb = model.encode(songs["text"].tolist(), normalize_embeddings=True, show_progress_bar=True) 

np.save("recipe_embeddings.npy", recipe_emb)
np.save("song_embeddings.npy", song_emb)
recipes.to_pickle("recipes_clean.pkl")
songs.to_pickle("songs_clean.pkl")

print("Done.", recipe_emb.shape, song_emb.shape)
print(recipes["text"].iloc[0])
print(songs["text"].iloc[0])

