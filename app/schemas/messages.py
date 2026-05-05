from pydantic import BaseModel

class MessageListIn(BaseModel):
    contents: list   