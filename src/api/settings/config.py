"""
    Модуль содержит настройки fastapi приложения.
"""

from pydantic import PostgresDsn, Field, TypeAdapter
from pydantic_settings import BaseSettings, SettingsConfigDict


# ======================================================================================================================
class DsProjectDbSettings(BaseSettings):
    """
        Настройки БД с возможностью разбивки DSN.
    """

    host: str = Field(..., min_length=1)  # Обязательное поле
    port: int = Field(..., gt=0, le=65535)
    user: str = Field(..., min_length=1)
    password: str = Field(..., min_length=1)
    dbname: str = Field(..., min_length=1)
    # ---------------
    echo: bool = Field(False)  # Только здесь оставляем default

    @property
    def url(self) -> str:  # PostgresDsnИспользуем встроенный тип для DSN
        """
            Собираем строку подключения с поддержкой валидации.
            :return:
        """

        # TypeAdapter(PostgresDsn).validate_python(dsn)

        return f"postgresql+asyncpg://{self.user}:{self.password}@{self.host}:{self.port}/{self.dbname}"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="DS_DB_",
        env_file_encoding="utf-8",
        # Игнорирует лишние поля в .env
        extra="forbid",  # Запрет лишних переменных forbid \ ignore
        # Регистронезависимые переменные
        # case_sensitive=False
    )


class Settings(BaseSettings):
    """
        Настройки fastapi приложения.
    """

    # -------------------------------------------- prefixes:
    api_prefix_federal: str = "/expense_coal/federal_district"
    api_prefix_country: str = "/expense_coal/country"

    # -------------------------------------------- DBs:
    ds_project_db: DsProjectDbSettings = DsProjectDbSettings()

    # -------------------------------------------- config_params:
    # model_config = SettingsConfigDict(
    #     env_file=".env",
    #     env_file_encoding="utf-8",
    #     extra="forbid"
    # )


# ======================================================================================================================
settings = Settings()

# class AuthJWT(BaseModel):
#     private_key_path: Path = BASE_DIR / "certs" / "jwt-private.pem"
#     public_key_path: Path = BASE_DIR / "certs" / "jwt-public.pem"
#     algorithm: str = "RS256"
#     access_token_expire_minutes: int = 15
#     refresh_token_expire_days: int = 30
#     # refresh_token_expire_minutes: int = 60 * 24 * 30
#     # access_token_expire_minutes: int = 3

# auth_jwt: AuthJWT = AuthJWT()

# db_echo: bool = True
