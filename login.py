from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import itertools

class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1550x800+0+0")

        # List of background images for slideshow
        self.bg_images = [
            r"C:\Users\DTech\Desktop\hotel management system\images\new3.jpg",
            r"C:\Users\DTech\Desktop\hotel management system\images\outside.jpg",
            r"C:\Users\DTech\Desktop\hotel management system\images\outside1.jpg",
            r"C:\Users\DTech\Desktop\hotel management system\images\outside2.jpg"
        ]
        
        # Create background label (will contain the slideshow)
        self.bg_label = Label(self.root)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        
        # Create static elements (login frame and icon)
        self.create_static_elements()
        
        # Start slideshow
        self.slideshow_iterator = itertools.cycle(self.bg_images)
        self.slide_delay = 3000  # 3 seconds between slides
        self.slideshow()

    def create_static_elements(self):
        """Create the login frame and logo that stay constant"""
        # Black login frame (exactly as you specified)
        self.frame = Frame(self.root, bg="black")
        self.frame.place(x=500, y=150, width=330, height=400)
        
        # "Get Started" label - ADDED THIS PROPERLY
        self.get_str = Label(self.frame, text="Get Started", 
                           font=("times new roman", 20, "bold"), 
                           fg="white", bg="black")
        self.get_str.place(x=95, y=125)
        
        # Login icon (exactly as you specified)
        img1 = Image.open(r"C:\Users\DTech\Desktop\hotel management system\images\login.png")
        img1 = img1.resize((100, 100), Image.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        self.lblimg1 = Label(image=self.photoimage1, bg="black", borderwidth=0)
        self.lblimg1.place(x=611, y=175, width=100, height=100)

    def resize_image(self, image_path):
        """Resize image to fit window while maintaining aspect ratio (1550x800)"""
        try:
            original_img = Image.open(image_path)
            window_width = 1550
            window_height = 850
            
            img_width, img_height = original_img.size
            ratio = min(window_width/img_width, window_height/img_height)
            new_width = int(img_width * ratio)
            new_height = int(img_height * ratio)
            
            return original_img.resize((new_width, new_height), Image.LANCZOS)
        except Exception as e:
            print(f"Error processing image: {e}")
            # Return black image if error occurs
            return Image.new('RGB', (window_width, window_height), (0, 0, 0))

    def slideshow(self):
        """Cycle through background images"""
        try:
            image_path = next(self.slideshow_iterator)
            resized_img = self.resize_image(image_path)
            self.current_bg = ImageTk.PhotoImage(resized_img)
            self.bg_label.config(image=self.current_bg)
            self.root.after(self.slide_delay, self.slideshow)
        except Exception as e:
            print(f"Slideshow error: {e}")
            # Restart slideshow if error occurs
            self.slideshow_iterator = itertools.cycle(self.bg_images)
            self.root.after(self.slide_delay, self.slideshow)

if __name__ == "__main__":
    root = Tk()
    app = Login_Window(root)
    root.mainloop()