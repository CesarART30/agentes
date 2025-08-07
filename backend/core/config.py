from pathlib import Path
from dotenv import load_dotenv

# ✅ Cargar el archivo .agents.env (con punto) antes de usar AgentsSettings
env_path = Path(__file__).parent / "envs" / ".agents.env"
load_dotenv(dotenv_path=env_path)

from .settings import AppSettings, DatabaseSettings, JWTSettings, AgentsSettings


class Settings:
    app = AppSettings()
    database = DatabaseSettings()
    jwt = JWTSettings()
    agents = AgentsSettings()


settings = Settings()
