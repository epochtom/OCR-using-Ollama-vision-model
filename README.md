Ollama Vision Project
A Python application that leverages the llama3.2-vision model via Ollama to process and analyze images.
Features

Interact with the powerful llama3.2-vision:11b model.
Simple graphical interface for uploading images.
Send images to the local Ollama server for analysis.

Prerequisites
Before you begin, ensure you have met the following requirements:

Python 3.7+ installed on your system.
pip (Python package installer) is up to date.
Sufficient disk space for the ~11B parameter model.
A stable internet connection to download the model.

Installation & Setup
Follow these steps to set up the project environment:

Install the Ollama Python Library:
pip install ollama


Pull the Vision Model:This command downloads the llama3.2-vision:11b model to your local machine. This may take a while depending on your internet speed.
ollama pull llama3.2-vision:11b


Start the Ollama Server:
ollama serve

Important: Before running this, ensure no other Ollama process is running.

On Windows: Open Task Manager (Ctrl+Shift+Esc) and end any Ollama tasks under the "Processes" tab.
On macOS/Linux: Use ps aux | grep ollama and kill <process_id> to stop any existing processes.


Install Application Dependencies:This installs the libraries for the graphical interface (tkinter), image handling (Pillow), and HTTP requests (requests).
pip install tkinter pillow requests

Note: tkinter is usually included with standard Python installations on Windows and macOS. If you encounter issues, you may need to install it via your system's package manager (e.g., apt-get on Ubuntu).


Usage

Run the Python Application:Navigate to the project directory in your terminal and execute the main Python script.
python app.py

(Replace app.py with the actual name of your application's main file)

Upload an Image:

The application window should open.
Click the "Upload Image" or similar button.
Select an image file (e.g., .jpg, .png) from your computer.
The application will send the image to the locally running Ollama server for processing.



Troubleshooting

"Port already in use" error: This means the Ollama server is already running. Cease it via Task Manager or kill the process as described above.
Model not found: Ensure the ollama pull llama3.2-vision:11b command finished successfully without errors.
ModuleNotFoundError: Double-check that all Python dependencies (ollama, Pillow, requests) are installed correctly in your Python environment.
