mkdir fastApi-omnicopy

cd fastAPi-omnicopy

python3 -m venv .venv

..venv/bin/activate

echo ".venv" > .gitignore


pip install --upgrade pip   # Check

pip install "fastapi[standard]"

pip freeze > requirements.txt

touch main.py

# With DB (SQLModel- https://sqlmodel.tiangolo.com/)
pip install sqlmodel

#update
pip freeze > requirements.txt


# To Run
(.venv) PS C:\Users\B.Shankar\Desktop\Learn Python\fastapi-sqlmodel> fastapi dev app/main.py 

or

#run.sh
