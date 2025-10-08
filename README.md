```bash
# Create project directory 
mkdir fastapi-omnicopy
cd fastapi-omnicopy

# Create and activate virtual environment
python3 -m venv .venv

# Activate virtual environment (Linux/macOS)
source .venv/bin/activate

# Activate virtual environment (Windows PowerShell)
.\.venv\Scripts\Activate.ps1

# Create .gitignore
echo ".venv" > .gitignore

# Upgrade pip
pip install --upgrade pip

# Install FastAPI with all standard dependencies
pip install "fastapi[standard]"

# Install SQLModel for database operations
pip install sqlmodel (SQLModel- https://sqlmodel.tiangolo.com/)

# Save dependencies
pip freeze > requirements.txt

# Create main application file
touch main.py

# Create app directory structure
mkdir -p app
touch app/__init__.py
touch app/main.py

# Run from project root (recommended)
fastapi dev app/main.py

or, Use run.sh to run the application
```
