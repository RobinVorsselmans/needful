"""Instellingen: .env wordt gevonden vanaf de projectroot, waar je de app ook start."""

from needful.settings import ROOT, Settings


def test_root_is_the_project_root():
    assert (ROOT / "pyproject.toml").is_file()


def test_env_file_in_the_start_folder_is_not_read(tmp_path, monkeypatch):
    # issue #13: vroeger las Settings de .env uit de map waar je de app start.
    # Start je elders, dan was de sleutel stil weg (of las hij een andere .env).
    monkeypatch.delenv("OPENROUTER_MODEL", raising=False)
    (tmp_path / ".env").write_text("OPENROUTER_MODEL=uit-de-verkeerde-map\n")
    monkeypatch.chdir(tmp_path)
    assert Settings().openrouter_model != "uit-de-verkeerde-map"


def test_env_file_of_the_project_root_is_read(tmp_path, monkeypatch):
    monkeypatch.delenv("OPENROUTER_MODEL", raising=False)
    env = tmp_path / ".env"
    env.write_text("OPENROUTER_MODEL=uit-de-projectroot\n")
    monkeypatch.setitem(Settings.model_config, "env_file", env)
    monkeypatch.chdir("/")
    assert Settings().openrouter_model == "uit-de-projectroot"
