from pathlib import Path

from modules.global_value import GlobalValue
from modules.utils import Utilities

class ShapelessConverter:

    @classmethod 
    def convert(cls, target: Path, ingredients: list[str], result: dict):
        return ("minecraft:recipe_shapeless", {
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
            "ingredients": cls.get_ingredients(ingredients),
            "result": Utilities.get_item_result(result)
        })

    @staticmethod
    def get_ingredients(ingredients: list[str]) -> list[dict]:
        converted: list[dict[str, str]] = []
        for ingredient in ingredients:
            converted.append(Utilities.resolve_item_reference(ingredient))
            
        return converted
    