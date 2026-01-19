import time

from dotenv import load_dotenv
from langchain_openai.chat_models import ChatOpenAI

load_dotenv()

model = ChatOpenAI(model="gpt-3.5-turbo")

completion = model.invoke("Hi there!")
# Hi!

completions = model.batch(["Hi there!", "Bye!"])
# ['Hi!', 'See you!']

response_text = ""

# Stream del modelo
for token_obj in model.stream("Bye!"):
    content = token_obj.content
    # Si es string
    if isinstance(content, str):
        response_text += content
        print(content, end="", flush=True)  # imprime sin salto de línea
        time.sleep(0.1)  # espera para efecto de “typing”
    # Si es lista de tokens
    elif isinstance(content, list):
        for c in content:
            if isinstance(c, str):
                response_text += c
                print(c, end="", flush=True)
                time.sleep(0.1)

# print("\n--- Respuesta completa ---")
# print(response_text)
