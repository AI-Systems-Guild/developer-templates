from guild_fastapi.config import Settings


def test_settings_use_private_safe_defaults() -> None:
    settings = Settings()

    assert settings.port == 8080
    assert settings.otel_enabled is False
    assert settings.otlp_endpoint is None
