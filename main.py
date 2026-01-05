
from tkinter import Frame, Label, Button, filedialog, messagebox
from tkinter import * 
import tkinter as tk
from PIL import Image
import os


# GUI implementation

#create a box with image  and button that toggles cpnvert and ready
#another blury box inside that says drop images here / open folder 
# counts number of images dropped

#START
#UPLOADING
#UPLOAD_SUCCESS
#CONVERTING
#DONE

#Tk()
# └── App (class)
#     └── MainFrame
#         ├── Background (Image)
#         └── OverlayFrame
#             ├── StatusLabel
#             ├── Icon / Spinner / Checkmark
#             ├── ProgressBar
#             └── ActionButton

# root = tk.Tk()
# root.mainloop()

# class ImagePDFProcessor:
#     def __init__(self):
#         pass

#     #  image_paths: A list of file paths (strings)
#     def process_and_save_images(image_paths):
#         pass

#     def image_input(images, pdf_name):
#         try:
#             image_to_pdf = Image.open(images[0])
#             image_to_pdf.save()
#             messagebox.showinfo("Success", "Images have been successfully converted to PDF.")
#         except Exception as e:
#             messagebox.showerror("Error", "Failed to convert")

#     def drag_drop():
#         images = filedialog.askopenfilenames()
#         return images

#     def pdf_output():
#         pdf = filedialog.asksaveasfilename()


class MainScreen(tk.Frame):
     def __init__(self):
        self.title("Image to PDF")
        self.dimensions = "400x300"
        



    

if __name__ == "__main__":  
    app = MainScreen()
    app.mainloop()




