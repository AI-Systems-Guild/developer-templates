from guild_service.config import Settings


def test_settings_use_safe_local_defaults() -> None:
    settings = Settings()

    assert settings.service_name == "guild-python-service"
    assert settings.log_level == "INFO"
    assert settings.otel_enabled is False
    assert settings.otlp_endpoint is None


def test_settings_read_environment_variables(monkeypatch) -> None:
    monkeypatch.setenv("GUILD_SERVICE_NAME", "test-worker")
    monkeypatch.setenv("GUILD_OTEL_ENABLED", "true")

    settings = Settings()

    assert settings.service_name == "test-worker"
    assert settings.otel_enabled is True
