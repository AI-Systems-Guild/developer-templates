import json
import logging

from guild_service.logging import JsonFormatter


def test_json_formatter_preserves_structured_fields() -> None:
    record = logging.LogRecord("test", logging.INFO, "test.py", 8, "started", (), None)
    record.request_id = "req-123"

    payload = json.loads(JsonFormatter().format(record))

    assert payload["severity"] == "INFO"
    assert payload["message"] == "started"
    assert payload["request_id"] == "req-123"
    assert payload["timestamp"].endswith("+00:00")
