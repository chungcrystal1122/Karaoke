import customtkinter as ctk
from tkinter import messagebox
from app.youtube_downloader import download_youtube_video
from app.vocal_separator import split_vocals
from app.paths import ensure_folder

def run_gui():
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("themes/violet.json")

    root = ctk.CTk()
    root.title("Song Separator")
    root.geometry("600x200")

    input_frame = ctk.CTkFrame(root)
    input_frame.pack(pady=20)

    label = ctk.CTkLabel(input_frame, text="YouTube URL:")
    label.grid(row=0, column=0, padx=10)

    url_entry = ctk.CTkEntry(input_frame, width=400)
    url_entry.grid(row=0, column=1, padx=10)

    status_label = ctk.CTkLabel(root, text="")
    status_label.pack(pady=10)


    def start_process():
        url = url_entry.get().strip()
        
        if not url:
            messagebox.showerror("Error", "Please enter a YouTube URL")
            return

        downloads = ensure_folder("downloads")
        separated = ensure_folder("separated")

        try:
            status_label.configure(text="Downloading...")
            root.update_idletasks()

            file_path = download_youtube_video(url, downloads)

            status_label.configure(text="Separating vocals...")
            root.update_idletasks()

            split_vocals(file_path, separated)

            status_label.configure(text="Done!")
            messagebox.showinfo("Success", "Karaoke track created!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    button = ctk.CTkButton(root, text="Split Sound", command=start_process)
    button.pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    run_gui()