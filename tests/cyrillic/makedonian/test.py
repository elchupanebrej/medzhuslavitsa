from pathlib import Path

from yaml import safe_load

from pytest_bdd.struct_bdd.model import Step


yaml_path = Path(__file__).parent / "makedonian_words_ascii_transliteration.bdd.yaml"
data = safe_load(yaml_path.read_text(encoding="utf-8"))
test_makedonian_words = Step.model_validate(data)
