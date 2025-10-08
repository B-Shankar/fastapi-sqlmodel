mkdir fastApi-omnicopy

cd fastAPi-omnicopy

python3 -m venv .venv

..venv/bin/activate

echo ".venv" > .gitignore


pip install --upgrade pip   # Check

pip install "fastapi[standard]"

pip freeze > requirements.txt

touch main.py


# To Run
fastapi dev main.py

# With DB (SQLModel- https://sqlmodel.tiangolo.com/)
pip install sqlmodel

#update
pip freeze > requirements.txt