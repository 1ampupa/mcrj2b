from pathlib import Path

from modules.utils import Utilities
from modules.global_value import GlobalValue

class ShapedConverter:

    @classmethod 
    def convert(cls, target: Path, pattern: list[str], key: dict, result: dict) -> tuple[str, dict]:
        return ("minecraft:recipe_shaped", {
            "description": {
                "identifier": f"{GlobalValue.NAMESPACE}:{target.stem}"
            },
            "tags": [
                "crafting_table"
            ],
            "unlock": [
                {
                    "context": "AlwaysUnlocked"
                }
            ],
            "pattern": pattern,
            "key": cls.get_key(key),
            "result": Utilities.get_item_result(result)
        })

    @staticmethod
    def get_key(key: dict) -> dict:
        converted: dict[str, dict[str, str]] = {}
        for k, v in key.items():
            converted[k] = Utilities.resolve_item_reference(v)
        
        return converted
    