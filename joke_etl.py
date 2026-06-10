import requests
import psycopg2

# EXTRACT
url = "https://official-joke-api.appspot.com/random_joke"

response = requests.get(url)
data = response.json()

# TRANSFORM
joke = {
    "joke_type": data["type"],
    "setup": data["setup"],
    "punchline": data["punchline"]
}

print(joke)

# LOAD
conn = psycopg2.connect(
    host="localhost",
    database="joke_db",
    user="postgres",
    password="postgres123"  # Replace with your PostgreSQL password
)

cursor = conn.cursor()

cursor.execute("""
    INSERT INTO jokes_data (
        joke_type,
        setup,
        punchline
    )
    VALUES (%s, %s, %s)
""", (
    joke["joke_type"],
    joke["setup"],
    joke["punchline"]
))

conn.commit()

cursor.close()
conn.close()

print("\nJoke inserted successfully!")
