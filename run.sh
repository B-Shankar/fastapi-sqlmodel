#!/bin/bash

# Navigate to the app directory
cd app

# Run the FastAPI app using Uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000
