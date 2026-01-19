import json

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

load_dotenv()

model = OpenAIEmbeddings(model="text-embedding-3-small")
embeddings = model.embed_documents(
    [
        "Hi there!",
        "Oh, hello!",
        "What's your name?",
        "My friends call me World",
        "Hello World!",
    ]
)

print(json.dumps(embeddings, indent=4))
# print(embeddings)
