import time

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import chain
from langchain_openai.chat_models import ChatOpenAI

load_dotenv()

model = ChatOpenAI(model="gpt-3.5-turbo")


template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant."),
        ("human", "{question}"),
    ]
)


@chain
def chatbot(values):
    prompt = template.invoke(values)
    for token in model.stream(prompt):
        yield token


# for part in chatbot.stream({"question": "Which model providers offer LLMs?"}):
#     print(part)

for part in chatbot.stream(
    {"question": "Which model providers offer LLMs (Large Language Models)?"}
):
    content = part.content
    # Si es string
    if isinstance(content, str):
        print(content, end="", flush=True)  # imprime sin salto de línea
        time.sleep(0.1)  # espera para efecto de “typing”
    # Si es lista de tokens
    elif isinstance(content, list):
        for c in content:
            if isinstance(c, str):
                print(c, end="", flush=True)
                time.sleep(0.1)
