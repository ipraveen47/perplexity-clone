from fastapi import FastAPI

from pydentic_models.chat_body import chat_body

app = FastAPI()



# chat 
@app.post("/chat")
def chat_endpoint(ChatBody):
    print(body.query)
    return body.query