from pathlib import Path

from modules.global_value import GlobalValue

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
            "result": cls.get_result(result)
        })

    @staticmethod
    def get_ingredients(ingredients: list[str]) -> list[dict]:
        converted: list = []
        for ingredient in ingredients:
            if (ingredient.startswith("#")):
                converted.append({"tag": ingredient.removeprefix("#")})
            else:
                converted.append({"item": ingredient})
            
        return converted
    
    @staticmethod
    def get_result(result: dict) -> dict :
        item: str = result.get("id", None)
        count: int = result.get("count", 1)
        if item is None:
            raise ValueError("Missing 'id' field in 'result' field.")
        converted: dict = {
            "item": item,
            "count": count
        }

        return converted
    