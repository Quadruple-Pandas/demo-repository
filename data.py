import pandas as pd 
import numpy as np
from sentence_transformers import SentenceTransformer 

model = SentenceTransformer("all-MiniLM-L6-v2")

# Recipes 
recipes = pd.read_csv("data/RAW_recipes.csv")
print("RECIPES")
print("Shape:", recipes.shape)
print(recipes[["name", "minutes", "tags", "ingredients"]].head())
print(recipes[["name", "ingredients", "tags"]].isna().sum())
print("Duplicate names:", recipes["name"].duplicated().sum())

# Songs 
songs = pd.read_csv("data/dataset.csv")
print("SONGS\n")
print("Shape:", songs.shape)
print(songs[["track_name", "artists", "track_genre", "energy", "valence"]].head())
print(songs[["track_name", "artists"]].isna().sum())
print("Duplicate track and artist rows:", songs.duplicated(["track_name", "artists"]).sum())
print("Number of genres:", songs["track_genre"].nunique())