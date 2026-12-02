import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

# Load the model once so we can compare the user's input to the saved data
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load the cleaned files instead of recreating everything from the CSV files
recipes = pd.read_pickle("recipes_clean.pkl")
recipe_embeddings = np.load("recipe_embeddings.npy")

songs_data = pd.read_pickle("songs_clean.pkl")
song_embeddings = np.load("song_embeddings.npy")

#Check for nonsensical ingredients
valid_ingredients = {
    " ".join(ingredient.upper().split())
    for ingredients in recipes["ingredients_clean"].dropna()
    for ingredient in ingredients.split(",")
    if ingredient.strip()
}

def unknown_ingredients(ingredients):
    return [ingredient.strip() for ingredient in ingredients if " ".join(ingredient.upper().split()) not in known_ingredients]


def recipe(ingredients):
    unknown = unknown_ingredients(ingredients)
    
    if unknown:
        stringI = "ingredient" if len(unknown) == 1 else "ingredients"
        raise ValueError(f"Unknown {stringI}: {', '.join(unknown)}")

    # Turn the ingredients into one sentence for the model
    query = ", ".join(ingredients)

    # Convert the user's ingredients into an embedding
    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    )

    # Compare the input to all of the recipe embeddings
    scores = recipe_embeddings @ query_embedding

    # Get the five recipes with the closest scores
    best_indexes = np.argsort(scores)[::-1][:5]

    # Save the recipe names so userProject.py can display them
    results = []

    for index in best_indexes:
        recipe_name = recipes.iloc[index]["name"]
        results.append(recipe_name)

    return results


def songs(mood):
    # Turn the mood words into one sentence for the model
    query = ", ".join(mood)

    # Convert the user's mood into an embedding
    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    )

    # Compare the input to all of the song embeddings
    scores = song_embeddings @ query_embedding

    # Get the five songs with the closest scores
    best_indexes = np.argsort(scores)[::-1][:5]

    # Save the song names and artists to display later
    results = []

    for index in best_indexes:
        song_name = songs_data.iloc[index]["track_name"]
        artist = songs_data.iloc[index]["artists"]
        results.append(f"{song_name} by {artist}")

    return results