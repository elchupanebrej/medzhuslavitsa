from pathlib import Path

from yaml import safe_load

from pytest_bdd.struct_bdd.model import Step


yaml_path = Path(__file__).parent / "church_slavonic_words_ascii_transliteration.bdd.yaml"
data = safe_load(yaml_path.read_text(encoding="utf-8"))
test_church_slavonic_words = Step.model_validate(data)
