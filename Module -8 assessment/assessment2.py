import os
import tkinter as tk
from tkinter import messagebox, Listbox, filedialog

# Create 'playlists' directory if not exists
if not os.path.exists("playlists"):
    os.makedirs("playlists")

# Playlist class
class Playlist:
    def __init__(self, name, songs):
        self.name = name.strip()
        self.songs = [song.strip() for song in songs if song.strip()]

    def is_valid(self):
        return bool(self.name and self.songs)

    def save_to_file(self):
        filename = f"playlists/playlist_{self.name}.txt"
        if os.path.exists(filename):
            raise FileExistsError("Playlist with this name already exists.")
        with open(filename, 'w') as f:
            for song in self.songs:
                f.write(song + '\n')


# GUI Application
class MusicBoxApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎵 MusicBox - Playlist Manager")
        self.root.geometry("600x400")

        # Playlist creation
        tk.Label(root, text="Playlist Name:").pack()
        self.playlist_name_entry = tk.Entry(root, width=50)
        self.playlist_name_entry.pack(pady=5)

        tk.Label(root, text="Song Titles (one per line):").pack()
        self.songs_text = tk.Text(root, height=5, width=50)
        self.songs_text.pack(pady=5)

        tk.Button(root, text="Save Playlist", command=self.save_playlist).pack(pady=5)

        # Playlist Viewer
        tk.Label(root, text="Existing Playlists:").pack(pady=10)
        self.playlist_listbox = Listbox(root, width=50)
        self.playlist_listbox.pack()
        self.playlist_listbox.bind("<<ListboxSelect>>", self.load_playlist)

        self.playlist_display = tk.Text(root, height=8, width=50)
        self.playlist_display.pack(pady=10)

        self.refresh_playlist_list()

    def save_playlist(self):
        name = self.playlist_name_entry.get()
        songs = self.songs_text.get("1.0", tk.END).splitlines()
        playlist = Playlist(name, songs)

        try:
            if not playlist.is_valid():
                raise ValueError("Playlist name or songs cannot be empty.")
            playlist.save_to_file()
            messagebox.showinfo("Success", f"Playlist '{name}' saved.")
            self.playlist_name_entry.delete(0, tk.END)
            self.songs_text.delete("1.0", tk.END)
            self.refresh_playlist_list()
        except FileExistsError as fe:
            messagebox.showerror("Error", str(fe))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def refresh_playlist_list(self):
        self.playlist_listbox.delete(0, tk.END)
        for file in os.listdir("playlists"):
            if file.endswith(".txt"):
                self.playlist_listbox.insert(tk.END, file)

    def load_playlist(self, event):
        selection = self.playlist_listbox.curselection()
        if not selection:
            return
        filename = self.playlist_listbox.get(selection[0])
        filepath = os.path.join("playlists", filename)
        try:
            with open(filepath, 'r') as f:
                content = f.read()
                self.playlist_display.delete("1.0", tk.END)
                self.playlist_display.insert(tk.END, f"🎵 {filename}\n\n{content}")
        except FileNotFoundError:
            messagebox.showerror("Error", "File not found.")
        except Exception as e:
            messagebox.showerror("Error", str(e))


# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = MusicBoxApp(root)
    root.mainloop()
