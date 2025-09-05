import tkinter as tk
from tkinter import filedialog, scrolledtext
from PIL import Image, ImageTk
import requests
import base64
import io
import json
from datetime import datetime

class OllamaVisionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Ollama Vision Chat")
        self.root.geometry("600x600")
        
        # Chat area (scrolled text)
        self.chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=15, state='disabled')
        self.chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        # Image preview area
        self.image_label = tk.Label(root, text="No image uploaded", background="lightgray")
        self.image_label.pack(padx=10, pady=5, fill=tk.X)
        
        # Prompt input
        self.prompt_label = tk.Label(root, text="Enter prompt (e.g., 'Extract text from image'):")
        self.prompt_label.pack(padx=10, pady=5)
        self.prompt_entry = tk.Entry(root, width=50)
        self.prompt_entry.insert(0, "Extract text from the provided image.")
        self.prompt_entry.pack(padx=10, pady=5)
        
        # Upload button
        self.upload_button = tk.Button(root, text="Upload Image & Send", command=self.upload_image)
        self.upload_button.pack(pady=10)
        
    def log_message(self, sender, message):
        self.chat_area.configure(state='normal')
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.chat_area.insert(tk.END, f"[{timestamp}] {sender}: {message}\n")
        self.chat_area.configure(state='disabled')
        self.chat_area.see(tk.END)
    
    def upload_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp")])
        if not file_path:
            return
        
        prompt = self.prompt_entry.get()
        if not prompt:
            self.log_message("Error", "Please enter a prompt.")
            return
        
        self.upload_button.config(state='disabled', text="Processing...")
        self.root.update()
        
        try:
            # Display image preview
            img = Image.open(file_path)
            img.thumbnail((200, 200))  # Resize for preview
            photo = ImageTk.PhotoImage(img)
            self.image_label.config(image=photo, text="")
            self.image_label.image = photo  # Keep reference
            
            # Log user action
            self.log_message("User", f"Uploaded image: {file_path}\nPrompt: {prompt}")
            
            # Convert image to base64
            with open(file_path, "rb") as image_file:
                base64_image = base64.b64encode(image_file.read()).decode('utf-8')
            
            # Send to Ollama API with streaming
            response = requests.post(
                "http://127.0.0.1:11434/api/generate",
                json={
                    "model": "llama3.2-vision:11b",
                    "prompt": prompt,
                    "images": [base64_image],
                    "stream": True
                },
                stream=True
            )
            response.raise_for_status()
            
            # Process streaming response
            full_response = ""
            for line in response.iter_lines():
                if line:
                    try:
                        json_line = json.loads(line.decode('utf-8'))
                        if "response" in json_line:
                            full_response += json_line["response"]
                    except json.JSONDecodeError as e:
                        self.log_message("Ollama", f"Error parsing response: {str(e)}")
                        return
            
            if full_response:
                self.log_message("Ollama", full_response)
            else:
                self.log_message("Ollama", "No response received from model.")
                
        except requests.RequestException as e:
            self.log_message("Ollama", f"Error: {str(e)}")
        finally:
            self.upload_button.config(state='normal', text="Upload Image & Send")

if __name__ == "__main__":
    root = tk.Tk()
    app = OllamaVisionApp(root)
    root.mainloop()