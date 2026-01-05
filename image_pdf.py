
import tkinter as tk

from tkinter import ttk
from tkinter import filedialog, messagebox, Image
import os
root = tk.Tk()
root.title("Converter App")

class MainFrame(tk.Tk):

    def __init__(self):
        super().__init__()
    # Initialize the main application window, through creating tkinter instance inside and calling the parent constructor using super(). for 
    # convinence. 
        self.title("Converter App")
        self.geometry("400x400")
        self.resizable(False, False)

    def background(window, img_path):
        img_path = "mainscreen.png"
        img = Image.open(img_path)
        bg_image = Image.tk.photoImage(img)

        canvas = tk.Canvas(window, width=400, height=400)
        canvas.pack(fill="both", expand=True)
        canvas.create_image(0, 0, image=bg_image, anchor="nw")
        canvas.image = bg_image #create an instance variable to prevent garbage collection
        return canvas

# 4 buttons 
# 1. status button - Convert to PDF (Disable it until images are uploaded)
# 2. status button - download button (Disable it until conversion is done)

    def convert_status_button(self):
        btn1 = ttk.Button(
            self,
            text="Convert to PDF",
            command=self.main_logic
        )
        self.canvas.create_window(200, 280, window=btn)

    def download_status_button(self):
        btn2 = ttk.Button(
            self,
            text="converting",
            command=self.main_logic
        )
        self.canvas.create_window(200, 280, window=btn)

    def icon_uploading(self):
        btn = ttk.Button(
            self,
            text="Uploading Images",
            command=self.drag_drop
        )
        self.canvas.create_window(200, 230, window=btn)

    def progress_bar(self):
        bar = ttk.Progressbar(
            self,
            length=250,
            mode="determinate"
        )
        self.canvas.create_window(200, 330, window=bar)
        return bar

    def status_text(self):
        self.status_var = tk.StringVar(value="Waiting for images...")
        lbl = ttk.Label(self, textvariable=self.status_var)
        self.canvas.create_window(200, 360, window=lbl)
        return lbl

    def drag_drop(self):
        files = filedialog.askopenfilenames(
            title="Select Images",
            filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp")]
        )

        if files:
            self.image_files = list(files)
            self.status_var.set(f"{len(files)} images selected")

    def main_logic(self):
        if not self.image_files:
            messagebox.showwarning("Error", "No images selected")
            return

        pdf_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF Files", "*.pdf")]
        )

        if not pdf_path:
            return

        self.progress["value"] = 0
        self.update_idletasks()

        try:
            self.logic.images_to_pdf(
                self.image_files,
                pdf_path,
                self.progress,
                self
            )
            self.status_var.set("Conversion completed!")
            messagebox.showinfo("Success", "PDF created successfully")

        except Exception as e:
            messagebox.showerror("Error", str(e))


class Mainlogic:

    def images_to_pdf(self, images, pdf_name, progress_bar, window):
        pil_images = []

        for i, img_path in enumerate(images):
            img = Image.open(img_path).convert("RGB")
            pil_images.append(img)

            progress_bar["value"] = (i + 1) / len(images) * 100
            window.update_idletasks()

        pil_images[0].save(
            pdf_name,
            save_all=True,
            append_images=pil_images[1:]
        )


    # def __init__(self):
    #     pass
    
    # def images_to_pdf(images, pdf_name):
    #     try:
    #         # create a new pdf file
    #         pdf = Image.open(images[0])
    #         pdf.save(pdf_name, "PDF" ,resolution=100.0, save_all=True, append_images=images[1:])
    #         messagebox.showinfo("Success", "Images have been successfully converted to PDF.")
    #     except Exception as e:
    #         messagebox.showerror("Error", "Failed to convert images to PDF.\nError: " + str(e))
 
    # def select_images():
    #     images = filedialog.askopenfilenames(title="Select Images", filetypes=(("Image files", "*.jpg;*.jpeg;*.png"),("All files", "*.*")), initialdir = "C:/")
    #     return images

    # def select_pdf():
    #     pdf = filedialog.asksaveasfilename(title="Save PDF As", defaultextension=".pdf", initialdir = "C:/", filetypes=(("PDF files", "*.pdf"),("All files", "*.*")))
    #     return pdf

def main():
    main_frame = MainFrame(root)

if __name__ == "__main__":
    main()