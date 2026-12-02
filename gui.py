import gradio as gr
import search

def recommend_songs(mood):
    if not mood.strip():
        return "Please enter a mood."

    mood_list = [mood.strip()]

    results = search.songs(mood_list)

    return "\n".join(
        f"{number}. {result}"
        for number, result in enumerate(results, start=1)
    )

def recommend_recipes(ingredients):
    if not ingredients.strip():
        return "Please enter at least one ingredient."

    ingredient_list = [
        item.strip()
        for item in ingredients.split(",")
        if item.strip()
    ]

# If user inputs an invalid or weird ingredient not in dataset
    try:
        results = search.recipe(ingredient_list)
    except ValueError as e:
        return str(e)

    return "\n".join(
        f"{number}. {result}"
        for number, result in enumerate(results, start=1)
    )

with gr.Blocks(title="Music & Recipe Recommender") as app:
    gr.Markdown("# 🎵 Music & 🍳 Recipe Recommender")
    gr.Markdown("Find music based on your mood or recipes based on your ingredients.")

    with gr.Tab("Music"):
        mood_input = gr.Textbox(
            label="How are you feeling?",
            placeholder="e.g. chill study music"
        )

        music_button = gr.Button("Recommend Songs")

        music_output = gr.Textbox(
            label="Recommendations",
            lines=6
        )

        music_button.click(
            fn=recommend_songs,
            inputs=mood_input,
            outputs=music_output
        )

    with gr.Tab("Recipes"):
        ingredient_input = gr.Textbox(
            label="What ingredients do you have?",
            placeholder="e.g. chicken, lettuce, bread"
        )

        recipe_button = gr.Button("Find Recipes")

        recipe_output = gr.Textbox(
            label="Recommendations",
            lines=6
        )

        recipe_button.click(
            fn=recommend_recipes,
            inputs=ingredient_input,
            outputs=recipe_output
        )

        if __name__ == "__main__":
            app.launch()