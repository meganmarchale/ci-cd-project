def test_env_variable_defaults_to_dev(monkeypatch):
    import app.main as myapp
    # default env should be dev
    assert myapp.env == "dev"

def test_env_variable_overrides(monkeypatch):
    monkeypatch.setenv("ENV_NAME", "qa")
    import importlib
    import app.main as myapp
    importlib.reload(myapp)
    assert myapp.env == "qa"
