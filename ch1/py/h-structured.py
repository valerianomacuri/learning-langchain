import json

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic import BaseModel

load_dotenv()

# to use structured output, we need to define a data model with pydantic

class AnswerWithJustification(BaseModel):
    """An answer to the user's question along with justification for the answer."""

    answer: str
    """The answer to the user's question"""
    justification: str
    """Justification for the answer"""


llm = ChatOpenAI(model="gpt-5-mini", temperature=0)

# `with_structured_output` returns a model wrapper that returns outputs formatted to match the given schema

structured_llm = llm.with_structured_output(AnswerWithJustification) 

raw_response  = structured_llm.invoke(
    "What weighs more, a pound of bricks or a pound of feathers")

# Convertir a AnswerWithJustification si es dict
if isinstance(raw_response, dict):
    response = AnswerWithJustification(**raw_response) # ** es para desempaquetar el dict y pasar los argumentos nombrados
else:
    response = raw_response  # ya es Pydantic

# Ahora `response` es de tipo AnswerWithJustification
print(response.answer)
print(response.justification)

# JSON bonito
print(json.dumps(response.model_dump(), indent=4))

print(json.dumps(response.__dict__, indent=4))
