import uvicorn

from guild_fastapi.config import get_settings


def main() -> None:
    settings = get_settings()
    uvicorn.run(
        "guild_fastapi.app:app",
        host="0.0.0.0",
        port=settings.port,
        log_config=None,
        access_log=False,
    )


if __name__ == "__main__":
    main()
