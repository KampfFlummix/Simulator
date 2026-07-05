import json
from pathlib import Path

from config import Action, build_action_map, ensure_default_config, load_config, save_config


def test_ensure_default_config_creates_file(tmp_path: Path):
    config_path = tmp_path / "settings.json"

    data = ensure_default_config(config_path)

    assert config_path.exists()
    assert data["key_map"]["w"] == "RT"
    assert data["key_map"]["space"] == "BTN_A"


def test_load_config_reads_existing_file(tmp_path: Path):
    config_path = tmp_path / "settings.json"
    config_path.write_text(json.dumps({"key_map": {"x": "BTN_B"}}), encoding="utf-8")

    data = load_config(config_path)

    assert data["key_map"]["x"] == "BTN_B"


def test_build_action_map_converts_strings_to_actions():
    action_map = build_action_map({"w": "RT", "space": "BTN_A"})

    assert action_map["w"] is Action.RT
    assert action_map["space"] is Action.BTN_A


def test_save_config_writes_updated_settings(tmp_path):
    config_path = tmp_path / "settings.json"
    config = {"key_map": {"w": "RT", "space": "BTN_A"}, "action_intensity": {"RT": 0.8}}

    saved = save_config(config, config_path)

    assert config_path.exists()
    assert saved["key_map"]["w"] == "RT"
    assert saved["action_intensity"]["RT"] == 0.8
