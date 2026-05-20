

class TestTypedGetters:
    def test_get_int(self):
        config = Config()
        config.set("app.port", "8080")
        assert config.get_int("app.port") == 8080
        assert isinstance(config.get_int("app.port"), int)

    def test_get_int_default(self):
        config = Config()
        assert config.get_int("nonexistent", 42) == 42

    def test_get_int_raises(self):
        config = Config()
        config.set("app.name", "hello")
        import pytest
        with pytest.raises(TypeError):
            config.get_int("app.name")

    def test_get_float(self):
        config = Config()
        config.set("app.timeout", "30.5")
        assert config.get_float("app.timeout") == 30.5
