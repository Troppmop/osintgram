from fastapi import FastAPI
from fastapi.concurrency import asynccontextmanager
from core.config import Config
from core.db import Database
from schemas.messages import MessageListIn




config = Config()


db = Database(config)

app = FastAPI()
db.connection.cursor().execute("""CREATE TABLE IF NOT EXISTS messages (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL
)""")
db.connection.commit()



@app.get("/")
def root():
    return {"message": "Hello World"}

@app.post("/messages")
def create_message(messages: MessageListIn):
    mdump = messages.model_dump()
    for message in mdump['contents']:
        print(f"Received message: {message}")
        db.connection.cursor().execute("INSERT INTO messages (content) VALUES (%s)", (message,))
    db.connection.commit()
    return {"message": "Messages received and stored in the database."}

@app.get('/messages')
def read_messages():
    db.connection.cursor().execute("SELECT content FROM messages")
    rows = db.connection.cursor().fetchall()
    messages = [row[0] for row in rows]
    return {"messages": messages}
