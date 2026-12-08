# Music & Recipe Recommender

A machine learning project that recommends **songs based on your mood** and **recipes based on the ingredients you have**.

- Type a feeling like `chill study music` → get 5 matching songs
- Type ingredients like `chicken, lettuce, bread` → get 5 matching recipes

## How It Works

The project uses the [SentenceTransformer](https://www.sbert.net/) model `all-MiniLM-L6-v2` to turn text into embeddings (lists of numbers that represent meaning).

1. The recipe and song datasets were cleaned and converted into embeddings ahead of time.
2. These are saved as `.pkl` (cleaned data) and `.npy` (embeddings) files, so the program doesn't have to recreate them every time it starts.
3. When you type something, your input is converted into an embedding and compared to the saved ones using cosine similarity.
4. The 5 closest matches are returned.

## Project Structure

| File | Purpose |
|---|---|
| `search.py` | Loads the saved data and embeddings; contains the `recipe()` and `songs()` recommendation functions |
| `userProject.py` | Command-line version of the app |
| `gui.py` | Browser-based interface built with Gradio |
| `data.py` | Explores the raw datasets (shape, missing values, duplicates) |
| `recipes_clean.pkl`, `songs_clean.pkl` | Cleaned recipe and song data (10,000 each) |
| `recipe_embeddings.npy`, `song_embeddings.npy` | Precomputed embeddings |
| `requirements.txt` | Python packages needed |

## Prerequisites

- Python 3.10 or newer

## Setup

1. Clone the repository:
   ```
   git clone https://github.com/Quadruple-Pandas/demo-repository.git
   cd demo-repository
   ```

2. Create and activate a virtual environment:

   **Windows**
   ```
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **Mac/Linux**
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
   This may take a few minutes the first time.

## Usage

**Browser interface (recommended)**
```
python gui.py
```
Then open http://127.0.0.1:7860 in your browser.

**Command-line version**
```
python userProject.py
```
- Press **F** to get song recommendations based on your mood
- Press **H** to get recipe recommendations based on your ingredients
- Press **Q** to quit

Separate multiple ingredients or moods with commas.

> The first run downloads the SentenceTransformer model (~90 MB), so it may take a minute to start.

## Data

Both datasets come from Kaggle:
- Recipes: (`RAW_recipes.csv`)
- Songs: (`dataset.csv`)

The raw CSV files are stored with Git LFS. You only need them to rebuild the cleaned data. The app itself runs from the `.pkl` and `.npy` files.

## Known Limitations

- Only ingredients that appear in the recipe dataset are accepted.
- Song recommendations are based on the text the song embeddings were built from, so results may not always match the mood closely.
