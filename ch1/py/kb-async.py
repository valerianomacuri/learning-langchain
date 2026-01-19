from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import chain
from langchain_openai.chat_models import ChatOpenAI

load_dotenv()

template = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant."),
        ("human", "{question}"),
    ]
)

model = ChatOpenAI(model="gpt-3.5-turbo")


@chain
async def chatbot(values):
    prompt = await template.ainvoke(values)
    return await model.ainvoke(prompt)


async def main():
    return await chatbot.ainvoke(
        {"question": "Which model providers offer LLMs (Large Language Models)?"}
    )


if __name__ == "__main__":
    import asyncio

    print(asyncio.run(main()).content)
