"""Tests for config environment override coercion."""
import os
from src.common.config import Config, _coerce_value


class TestCoerceValue:
    def test_coerce_int(self):
        assert _coerce_value("8080") == 8080
        assert _coerce_value("-1") == -1
        assert isinstance(_coerce_value("0"), int)

    def test_coerce_float(self):
        assert _coerce_value("3.14") == 3.14
        assert _coerce_value("-0.5") == -0.5

    def test_coerce_string(self):
        assert _coerce_value("hello") == "hello"
        assert _coerce_value("true") == "true"
        assert _coerce_value("") == ""

    def test_env_override_int(self):
        os.environ["AO_APP_PORT"] = "8080"
        config = Config()
        assert config.get("app.port") == 8080
        assert isinstance(config.get("app.port"), int)
        del os.environ["AO_APP_PORT"]

    def test_env_override_float(self):
        os.environ["AO_TIMEOUT"] = "30.5"
        config = Config()
        assert config.get("timeout") == 30.5
        assert isinstance(config.get("timeout"), float)
        del os.environ["AO_TIMEOUT"]

    def test_env_override_string(self):
        os.environ["AO_APP_NAME"] = "my-app"
        config = Config()
        assert config.get("app.name") == "my-app"
        assert isinstance(config.get("app.name"), str)
        del os.environ["AO_APP_NAME"]


class TestBranchProtection:
    def test_branch_replacement_raises(self):
        """Setting a scalar where a dict exists should raise TypeError."""
        config = Config()
        config.set("app", {"name": "test", "port": 8080})
        import pytest
        with pytest.raises(TypeError, match="Cannot replace config branch"):
            config.set("app", "scalar_value")

    def test_nested_set_still_works(self):
        """Setting a specific nested key should still work."""
        config = Config()
        config.set("app.name", "test")
        assert config.get("app.name") == "test"
        assert isinstance(config.get("app"), dict)
