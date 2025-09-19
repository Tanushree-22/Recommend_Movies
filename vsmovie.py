import tkinter as tk
from tkinter import messagebox, ttk
from pymongo import MongoClient

# ------------------ MongoDB Connection ------------------
client = MongoClient(" your connection string")  # change URI if using Atlas
db = client["movies"]
movies_coll = db["movie"]

# ------------------ Preload Movies ------------------
def preload_movies():
    """Clear DB and preload 30 movies"""
    movies_coll.delete_many({})  # clear old data

    sample_movies = [
    {"title": "Inception", "genre": "Sci-Fi", "rating": 8.8},
    {"title": "The Dark Knight", "genre": "Action", "rating": 9.0},
    {"title": "Interstellar", "genre": "Sci-Fi", "rating": 8.6},
    {"title": "Parasite", "genre": "Thriller", "rating": 8.6},
    {"title": "The Godfather", "genre": "Crime", "rating": 9.2},
    {"title": "The Shawshank Redemption", "genre": "Drama", "rating": 9.3},
    {"title": "Avengers: Endgame", "genre": "Action", "rating": 8.4},
    {"title": "The Matrix", "genre": "Sci-Fi", "rating": 8.7},
    {"title": "Titanic", "genre": "Romance", "rating": 7.8},
    {"title": "Forrest Gump", "genre": "Drama", "rating": 8.8},
    {"title": "Gladiator", "genre": "Action", "rating": 8.5},
    {"title": "Joker", "genre": "Drama", "rating": 8.5},
    {"title": "The Lion King", "genre": "Animation", "rating": 8.5},
    {"title": "Coco", "genre": "Animation", "rating": 8.4},
    {"title": "Inside Out", "genre": "Animation", "rating": 8.1},
    {"title": "Frozen", "genre": "Animation", "rating": 7.4},
    {"title": "Finding Nemo", "genre": "Animation", "rating": 8.1},
    {"title": "Shrek", "genre": "Animation", "rating": 7.9},
    {"title": "Moana", "genre": "Animation", "rating": 7.6},
    {"title": "Zootopia", "genre": "Animation", "rating": 8.0},
    {"title": "The Avengers", "genre": "Action", "rating": 8.0},
    {"title": "Iron Man", "genre": "Action", "rating": 7.9},
    {"title": "Black Panther", "genre": "Action", "rating": 7.3},
    {"title": "Doctor Strange", "genre": "Action", "rating": 7.5},
    {"title": "Captain America: Civil War", "genre": "Action", "rating": 7.8},
    {"title": "Spider-Man: No Way Home", "genre": "Action", "rating": 8.3},
    {"title": "Guardians of the Galaxy", "genre": "Action", "rating": 8.0},
    {"title": "Deadpool", "genre": "Action", "rating": 8.0},
    {"title": "Wonder Woman", "genre": "Action", "rating": 7.4},
    {"title": "Aquaman", "genre": "Action", "rating": 7.0},
    {"title": "The Batman", "genre": "Action", "rating": 7.9},
    {"title": "The Irishman", "genre": "Crime", "rating": 7.8},
    {"title": "The Wolf of Wall Street", "genre": "Biography", "rating": 8.2},
    {"title": "Django Unchained", "genre": "Western", "rating": 8.4},
    {"title": "Pulp Fiction", "genre": "Crime", "rating": 8.9},
    {"title": "Fight Club", "genre": "Drama", "rating": 8.8},
    {"title": "The Social Network", "genre": "Drama", "rating": 7.7},
    {"title": "The Imitation Game", "genre": "Biography", "rating": 8.0},
    {"title": "La La Land", "genre": "Romance", "rating": 8.0},
    {"title": "Whiplash", "genre": "Drama", "rating": 8.5},
    {"title": "The Pursuit of Happyness", "genre": "Drama", "rating": 8.0},
    {"title": "The Revenant", "genre": "Adventure", "rating": 8.0},
    {"title": "Mad Max: Fury Road", "genre": "Action", "rating": 8.1},
    {"title": "The Hunger Games", "genre": "Adventure", "rating": 7.2},
    {"title": "Frozen II", "genre": "Animation", "rating": 6.8},
    {"title": "The Incredibles", "genre": "Animation", "rating": 8.0},
    {"title": "The Incredibles 2", "genre": "Animation", "rating": 7.6},
    {"title": "Ratatouille", "genre": "Animation", "rating": 8.0},
    {"title": "Soul", "genre": "Animation", "rating": 8.1},
    {"title": "Up", "genre": "Animation", "rating": 8.2}
]

    movies_coll.insert_many(sample_movies)

# ------------------ GUI Functions ------------------
def add_movie_gui():
    """GUI to add a new movie"""
    add_window = tk.Toplevel(root)
    add_window.title("Add Movie")

    tk.Label(add_window, text="Title:").grid(row=0, column=0, padx=5, pady=5)
    title_entry = tk.Entry(add_window)
    title_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(add_window, text="Genre:").grid(row=1, column=0, padx=5, pady=5)
    genre_entry = tk.Entry(add_window)
    genre_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(add_window, text="Rating (0–10):").grid(row=2, column=0, padx=5, pady=5)
    rating_entry = tk.Entry(add_window)
    rating_entry.grid(row=2, column=1, padx=5, pady=5)

    def save_movie():
        try:
            movie = {
                "title": title_entry.get(),
                "genre": genre_entry.get(),
                "rating": float(rating_entry.get())
            }
            movies_coll.insert_one(movie)
            messagebox.showinfo("Success", "✅ Movie added successfully!")
            add_window.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"❌ Failed: {e}")

    tk.Button(add_window, text="Save", command=save_movie).grid(row=3, column=0, columnspan=2, pady=10)

def show_movies_gui():
    """Show all movies"""
    movies = list(movies_coll.find())
    window = tk.Toplevel(root)
    window.title("All Movies")

    tree = ttk.Treeview(window, columns=("Title", "Genre", "Rating"), show="headings")
    tree.heading("Title", text="Title")
    tree.heading("Genre", text="Genre")
    tree.heading("Rating", text="Rating")

    for movie in movies:
        tree.insert("", tk.END, values=(movie["title"], movie["genre"], movie["rating"]))

    tree.pack(fill=tk.BOTH, expand=True)

def recommend_movies_gui():
    """Recommend movies by genre and min rating"""
    rec_win = tk.Toplevel(root)
    rec_win.title("Recommend Movies")

    tk.Label(rec_win, text="Genre:").grid(row=0, column=0, padx=5, pady=5)
    genre_entry = tk.Entry(rec_win)
    genre_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(rec_win, text="Min Rating:").grid(row=1, column=0, padx=5, pady=5)
    rating_entry = tk.Entry(rec_win)
    rating_entry.grid(row=1, column=1, padx=5, pady=5)

    def find_movies():
        genre = genre_entry.get().strip()
        try:
            min_rating = float(rating_entry.get())
        except:
            min_rating = 0.0

        query = {"genre": {"$regex": genre, "$options": "i"}, "rating": {"$gte": min_rating}}
        results = list(movies_coll.find(query))

        result_win = tk.Toplevel(rec_win)
        result_win.title("Results")

        if not results:
            tk.Label(result_win, text="❌ No movies found!").pack()
            return

        tree = ttk.Treeview(result_win, columns=("Title", "Genre", "Rating"), show="headings")
        tree.heading("Title", text="Title")
        tree.heading("Genre", text="Genre")
        tree.heading("Rating", text="Rating")

        for movie in results:
            tree.insert("", tk.END, values=(movie["title"], movie["genre"], movie["rating"]))

        tree.pack(fill=tk.BOTH, expand=True)

    tk.Button(rec_win, text="Find", command=find_movies).grid(row=2, column=0, columnspan=2, pady=10)

# ------------------ Main Tkinter Window ------------------
root = tk.Tk()
root.title("🎬 Movie Recommendation System")
root.geometry("400x400")

# Load movies
preload_movies()

tk.Label(root, text="🎬 Movie Recommendation System", font=("Arial", 14, "bold")).pack(pady=20)
tk.Button(root, text="➕ Add Movie", width=25, command=add_movie_gui).pack(pady=5)
tk.Button(root, text="📋 Show Movies", width=25, command=show_movies_gui).pack(pady=5)
tk.Button(root, text="⭐ Recommend Movies", width=25, command=recommend_movies_gui).pack(pady=5)
tk.Button(root, text="❌ Exit", width=25, command=root.quit).pack(pady=20)

root.mainloop()