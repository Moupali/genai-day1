import os
from dataclasses import dataclass

from dotenv import load_dotenv
load_dotenv()


@dataclass(frozen=True)
class Settings:
    app_name: str
    environment: str


def load_settings() -> Settings:

    app_name = os.getenv("APP_NAME", "insurance-knowledge-assistant")
    environment = os.getenv("APP_ENV", "local")

    if not app_name.strip():
        raise ValueError("APP_NAME must not be empty")

    allowed_environments = {"local", "test", "staging", "production"}
    if environment not in allowed_environments:
        raise ValueError(
            f"APP_ENV must be one of: {', '.join(sorted(allowed_environments))}"
        )

    return Settings(app_name=app_name, environment=environment)


if __name__ == "__main__":
    settings = load_settings()
    print(f"Application: {settings.app_name}")
    print(f"Environment: {settings.environment}")