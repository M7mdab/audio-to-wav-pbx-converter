import os
import webbrowser
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pydub import AudioSegment


APP_NAME = "Issabel IVR Audio Converter"
APP_VERSION = "1.0"
CREATED_BY = "Engineer Mohammad Abbarah"

LINKEDIN_URL = "www.linkedin.com/in/mhmd-abbarh"
GITHUB_URL = "https://github.com/M7mdab"
EMAIL = "mhmd.ab95@outlook.sa"


class IVRConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title(f"{APP_NAME} v{APP_VERSION}")
        self.root.geometry("720x560")
        self.root.resizable(False, False)

        self.input_files = []
        self.output_folder = ""

        self.set_icon()
        self.create_menu()
        self.create_ui()

    def set_icon(self):
        try:
            if os.path.exists("assets/app_icon.ico"):
                self.root.iconbitmap("assets/app_icon.ico")
        except Exception:
            pass

    def create_menu(self):
        menu_bar = tk.Menu(self.root)

        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Select Files", command=self.select_files)
        file_menu.add_command(label="Select Output Folder", command=self.select_output_folder)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)

        menu_bar.add_cascade(label="File", menu=file_menu)
        menu_bar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menu_bar)

    def create_ui(self):
        header_frame = tk.Frame(self.root)
        header_frame.pack(pady=15)

        title_label = tk.Label(
            header_frame,
            text=APP_NAME,
            font=("Arial", 18, "bold")
        )
        title_label.pack()

        version_label = tk.Label(
            header_frame,
            text=f"Version {APP_VERSION}",
            font=("Arial", 10)
        )
        version_label.pack()

        files_frame = tk.LabelFrame(self.root, text="Selected Files", padx=10, pady=10)
        files_frame.pack(fill="x", padx=20, pady=10)

        self.files_listbox = tk.Listbox(files_frame, height=8)
        self.files_listbox.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(files_frame)
        scrollbar.pack(side="right", fill="y")

        self.files_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.files_listbox.yview)

        buttons_frame = tk.Frame(self.root)
        buttons_frame.pack(pady=5)

        select_files_btn = tk.Button(
            buttons_frame,
            text="Select Files",
            width=20,
            command=self.select_files
        )
        select_files_btn.grid(row=0, column=0, padx=5)

        clear_btn = tk.Button(
            buttons_frame,
            text="Clear List",
            width=20,
            command=self.clear_files
        )
        clear_btn.grid(row=0, column=1, padx=5)

        output_frame = tk.LabelFrame(self.root, text="Output Folder", padx=10, pady=10)
        output_frame.pack(fill="x", padx=20, pady=10)

        self.output_entry = tk.Entry(output_frame, width=75)
        self.output_entry.pack(side="left", padx=5)

        browse_btn = tk.Button(
            output_frame,
            text="Browse",
            command=self.select_output_folder
        )
        browse_btn.pack(side="left")

        progress_frame = tk.Frame(self.root)
        progress_frame.pack(fill="x", padx=20, pady=10)

        self.progress = ttk.Progressbar(
            progress_frame,
            orient="horizontal",
            length=670,
            mode="determinate"
        )
        self.progress.pack()

        self.status_label = tk.Label(
            self.root,
            text="Status: Waiting...",
            fg="blue"
        )
        self.status_label.pack(pady=5)

        convert_btn = tk.Button(
            self.root,
            text="Convert All Files",
            width=30,
            height=2,
            bg="#2e7d32",
            fg="white",
            font=("Arial", 11, "bold"),
            command=self.convert_files
        )
        convert_btn.pack(pady=10)

        log_frame = tk.LabelFrame(self.root, text="Log", padx=10, pady=10)
        log_frame.pack(fill="both", expand=True, padx=20, pady=10)

        self.log_text = tk.Text(log_frame, height=7)
        self.log_text.pack(fill="both", expand=True)

        footer_frame = tk.Frame(self.root)
        footer_frame.pack(pady=8)

        created_label = tk.Label(
            footer_frame,
            text=f"Created by: {CREATED_BY}",
            font=("Arial", 9)
        )
        created_label.grid(row=0, column=0, padx=10)

        linkedin_btn = tk.Button(
            footer_frame,
            text="LinkedIn",
            command=lambda: webbrowser.open(LINKEDIN_URL)
        )
        linkedin_btn.grid(row=0, column=1, padx=5)

        github_btn = tk.Button(
            footer_frame,
            text="GitHub",
            command=lambda: webbrowser.open(GITHUB_URL)
        )
        github_btn.grid(row=0, column=2, padx=5)

        about_btn = tk.Button(
            footer_frame,
            text="About",
            command=self.show_about
        )
        about_btn.grid(row=0, column=3, padx=5)

    def select_files(self):
        files = filedialog.askopenfilenames(
            title="Select Audio / Video Files",
            filetypes=[
                ("Media files", "*.mp3 *.mp4 *.wav *.m4a *.aac *.ogg *.flac"),
                ("All files", "*.*")
            ]
        )

        if files:
            self.input_files = list(files)
            self.refresh_file_list()
            self.log(f"Selected {len(self.input_files)} file(s).")

    def refresh_file_list(self):
        self.files_listbox.delete(0, tk.END)

        for file_path in self.input_files:
            self.files_listbox.insert(tk.END, os.path.basename(file_path))

    def clear_files(self):
        self.input_files = []
        self.files_listbox.delete(0, tk.END)
        self.progress["value"] = 0
        self.status_label.config(text="Status: Waiting...")
        self.log("File list cleared.")

    def select_output_folder(self):
        folder = filedialog.askdirectory(title="Select Output Folder")

        if folder:
            self.output_folder = folder
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, folder)
            self.log(f"Output folder selected: {folder}")

    def convert_files(self):
        if not self.input_files:
            messagebox.showwarning("Warning", "Please select files first.")
            return

        self.output_folder = self.output_entry.get().strip()

        if not self.output_folder:
            messagebox.showwarning("Warning", "Please select output folder.")
            return

        if not os.path.exists(self.output_folder):
            messagebox.showerror("Error", "Output folder does not exist.")
            return

        total_files = len(self.input_files)
        success_count = 0
        failed_files = []

        self.progress["maximum"] = total_files
        self.progress["value"] = 0

        self.log("Starting conversion...")
        self.log("----------------------------------------")

        for index, input_file in enumerate(self.input_files, start=1):
            file_name = os.path.basename(input_file)

            try:
                self.status_label.config(
                    text=f"Status: Converting {index}/{total_files} - {file_name}"
                )
                self.root.update()

                base_name = os.path.splitext(file_name)[0]
                output_file = os.path.join(self.output_folder, f"{base_name}.wav")

                counter = 1
                while os.path.exists(output_file):
                    output_file = os.path.join(
                        self.output_folder,
                        f"{base_name}_{counter}.wav"
                    )
                    counter += 1

                audio = AudioSegment.from_file(input_file)

                audio = audio.set_channels(1)
                audio = audio.set_frame_rate(8000)
                audio = audio.set_sample_width(2)

                audio.export(output_file, format="wav")

                success_count += 1
                self.log(f"✓ Converted: {file_name} -> {os.path.basename(output_file)}")

            except Exception as e:
                failed_files.append(file_name)
                self.log(f"✗ Failed: {file_name}")
                self.log(f"  Error: {str(e)}")

            self.progress["value"] = index
            self.root.update()

        self.status_label.config(text="Status: Done")
        self.log("----------------------------------------")
        self.log(f"Done. Success: {success_count}, Failed: {len(failed_files)}")

        if failed_files:
            messagebox.showwarning(
                "Completed with errors",
                f"Converted: {success_count}\nFailed: {len(failed_files)}"
            )
        else:
            messagebox.showinfo(
                "Success",
                f"All files converted successfully.\nTotal: {success_count}"
            )

    def show_about(self):
        about_window = tk.Toplevel(self.root)
        about_window.title("About")
        about_window.geometry("430x320")
        about_window.resizable(False, False)

        try:
            if os.path.exists("assets/app_icon.ico"):
                about_window.iconbitmap("assets/app_icon.ico")
        except Exception:
            pass

        tk.Label(
            about_window,
            text=APP_NAME,
            font=("Arial", 15, "bold")
        ).pack(pady=15)

        tk.Label(
            about_window,
            text=f"Version {APP_VERSION}",
            font=("Arial", 10)
        ).pack(pady=3)

        tk.Label(
            about_window,
            text=f"Created by:\n{CREATED_BY}",
            font=("Arial", 11, "bold")
        ).pack(pady=10)

        tk.Label(
            about_window,
            text="This application converts audio and video files\n"
                 "to WAV format compatible with Issabel / Asterisk IVR.\n\n"
                 "Output format: WAV, Mono, 8000Hz, 16-bit PCM",
            justify="center",
            font=("Arial", 9)
        ).pack(pady=5)

        tk.Button(
            about_window,
            text="Open LinkedIn",
            width=20,
            command=lambda: webbrowser.open(LINKEDIN_URL)
        ).pack(pady=3)

        tk.Button(
            about_window,
            text="Open GitHub",
            width=20,
            command=lambda: webbrowser.open(GITHUB_URL)
        ).pack(pady=3)

        tk.Label(
            about_window,
            text=f"Email: {EMAIL}",
            font=("Arial", 9)
        ).pack(pady=5)

        tk.Button(
            about_window,
            text="Close",
            width=15,
            command=about_window.destroy
        ).pack(pady=10)

    def log(self, message):
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = IVRConverterApp(root)
    root.mainloop()