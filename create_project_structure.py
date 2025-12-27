import os

# ===============================
# CONFIGURATION
# ===============================
BASE_PATH = r"C:\Portfolio"
PROJECT_NAME = "sentiment-analysis-chatgpt"

# ===============================
# FOLDER STRUCTURE
# ===============================
folders = [
    "data/raw",
    "data/processed",
    "src",
    "notebooks",
    "outputs/figures",
    "logs"
]

files = [
    "main.py",
    "README.md",
    "requirements.txt",
    ".gitignore",
    "src/__init__.py",
    "src/config.py",
    "src/data_cleaning.py",
    "src/sentiment_model.py",
    "src/visualization.py"
]

# ===============================
# CREATE PROJECT
# ===============================
project_path = os.path.join(BASE_PATH, PROJECT_NAME)

os.makedirs(project_path, exist_ok=True)

for folder in folders:
    os.makedirs(os.path.join(project_path, folder), exist_ok=True)

for file in files:
    file_path = os.path.join(project_path, file)
    if not os.path.exists(file_path):
        with open(file_path, "w") as f:
            pass

print("✅ Project folder structure created successfully!")
print(f"📁 Location: {project_path}")
