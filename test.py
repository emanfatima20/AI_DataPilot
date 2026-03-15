import requests

url = "https://emannn2004-ai-dataanalyst.hf.space/sqlite"  # <-- note: /sqlite for uploaded file

# Path to your local SQLite file
sqlite_file_path = "Car_Database.db"

# User query
user_query = "list all car models"

# Open the file in binary mode and send as 'file' in multipart form
with open(sqlite_file_path, "rb") as f:
    files = {"file": (sqlite_file_path, f, "application/octet-stream")}
    data = {"user_query": user_query}

    response = requests.post(url, files=files, data=data)

if response.status_code == 200:
    result = response.json()
    print("Generated SQL:", result["sql"])
    print("\nQuery Result:", result["result"])
else:
    print(f"Error: {response.status_code}")
    print(response.text)
