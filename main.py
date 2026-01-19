
# env_loader.py
from dotenv import load_dotenv

# Cargar automáticamente el .env
load_dotenv()

# Opcional: imprimir todas las variables cargadas (solo para debug)
# print({k: os.getenv(k) for k in ["OPENAI_API_KEY", "ANOTHER_API_KEY"]})

import ch1.py.a_llm  # pyright: ignore[reportMissingImports]  # noqa: F401
