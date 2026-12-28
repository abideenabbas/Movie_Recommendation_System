
import tkinter as tk
from tkinter import ttk, messagebox

movies = [
    ("Avengers", "Action", ["Iron Man", "Thor", "Captain America"]),
    ("Iron Man", "Action", ["Avengers", "Spider-Man", "Batman"]),
    ("Thor", "Action", ["Avengers", "Iron Man", "Superman"]),
    ("Titanic", "Romance", ["The Notebook", "Me Before You"]),
    ("The Notebook", "Romance", ["Titanic", "Me Before You"]),
    ("Me Before You", "Romance", ["Titanic", "The Notebook"]),
    ("Batman", "Action", ["Superman", "Joker", "Iron Man"]),
    ("Superman", "Action", ["Batman", "Thor", "Avengers"]),
    ("Joker", "Drama", ["Batman", "The Dark Knight"]),
    ("Avatar", "Sci-Fi", ["Interstellar", "The Martian"]),
    ("Interstellar", "Sci-Fi", ["Avatar", "The Martian"]),
    ("The Martian", "Sci-Fi", ["Interstellar", "Avatar"]),
    ("Spider-Man", "Action", ["Iron Man", "Avengers", "Superman"]),
    ("The Dark Knight", "Drama", ["Batman", "Joker"]),
    ("Frozen", "Animation", ["Toy Story", "Finding Nemo"]),
    ("Toy Story", "Animation", ["Frozen", "Finding Nemo"]),
    ("Finding Nemo", "Animation", ["Toy Story", "Frozen"]),
    ("Fast and Furious", "Action", ["Avengers", "Iron Man"]),
    ("The Conjuring", "Horror", ["Annabelle", "It"]),
    ("Annabelle", "Horror", ["The Conjuring", "It"])
]

root = tk.Tk()
root.title("Movie Recommendation System")
root.geometry("700x600")
root.configure(bg="#172033")
root.resizable(False, False)

title = tk.Label(
    root,
    text="MOVIE RECOMMENDATION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#172033",
    fg="white"
)
title.pack(pady=25)

subtitle = tk.Label(
    root,
    text="Discover Movies You May Like!",
    font=("Arial", 12),
    bg="#172033",
    fg="#b8c7dc"
)
subtitle.pack()

tk.Label(
    root,
    text="Select Your Favourite Movie",
    font=("Arial", 12, "bold"),
    bg="#172033",
    fg="white"
).pack(pady=15)

movie_names = [movie[0] for movie in movies]

movie_box = ttk.Combobox(
    root,
    values=movie_names,
    state="readonly",
    width=35,
    font=("Arial", 12)
)
movie_box.pack(pady=5)
movie_box.set("Avengers")


def recommend():
    selected = movie_box.get()

    for movie in movies:
        if movie[0] == selected:
            result.delete("1.0", tk.END)
            result.insert(tk.END, "Selected Movie: " + movie[0] + "\n")
            result.insert(tk.END, "Genre: " + movie[1] + "\n\n")
            result.insert(tk.END, "Recommended Movies:\n\n")

            for item in movie[2]:
                result.insert(tk.END, "  ★ " + item + "\n")
            return


def show_genre():
    genre = genre_box.get()
    result.delete("1.0", tk.END)
    result.insert(tk.END, "Movies in " + genre + " Genre:\n\n")

    found = False

    for movie in movies:
        if movie[1] == genre:
            result.insert(tk.END, "  ★ " + movie[0] + "\n")
            found = True

    if not found:
        result.insert(tk.END, "No movies found.")


tk.Button(
    root,
    text="Recommend Movies",
    command=recommend,
    bg="#2878d0",
    fg="white",
    font=("Arial", 12, "bold"),
    width=22,
    pady=8
).pack(pady=15)

tk.Label(
    root,
    text="OR Select Movie Genre",
    bg="#172033",
    fg="white",
    font=("Arial", 11, "bold")
).pack(pady=5)

genre_box = ttk.Combobox(
    root,
    values=["Action", "Romance", "Drama", "Sci-Fi", "Animation", "Horror"],
    state="readonly",
    width=30
)
genre_box.pack(pady=5)
genre_box.set("Action")

tk.Button(
    root,
    text="Find Movies by Genre",
    command=show_genre,
    bg="#16856b",
    fg="white",
    font=("Arial", 11, "bold"),
    width=22,
    pady=7
).pack(pady=10)

result = tk.Text(
    root,
    height=10,
    width=55,
    font=("Arial", 11),
    bg="#26364f",
    fg="white",
    insertbackground="white"
)
result.pack(pady=15)

tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    bg="#b83b48",
    fg="white",
    font=("Arial", 11, "bold"),
    width=12
).pack(pady=5)

root.mainloop()
