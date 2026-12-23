import json
import io
from pathlib import Path
from typing import Any

from modules.global_value import GlobalValue

class Conversion:

    BE_VERSION = "1.26.70"

    @classmethod
    def get_contents(cls, input_dir: Path) -> list[Path] :
        item_count: int = 0
        items: list[Path] = []

        if not input_dir.exists():
            print("[FAIL] .input folder not found or can't be accessed!")
            input("Press return to exit.")
            return []

        items = list(input_dir.rglob("*.json"))
        print(f"[INFO] Found {len(items)} .json item(s).")
        return items
    
    @classmethod
    def try_convert(cls, target: Path) -> bool:
        name: str = target.name
        output_file: Path = GlobalValue.OUTPUT_DIR / target
        output_file = GlobalValue.OUTPUT_DIR / output_file.relative_to(".output/.input")
        output_file.parent.mkdir(parents=True, exist_ok=True)
        result: dict = {
            "format_version": cls.BE_VERSION
        }
        try: 
            with target.open("r", encoding="utf-8") as file:
                data: dict = json.load(file)
                recipe_type = data.get("type", None)

                if recipe_type is None:
                    print(f"[FAIL] {name} has no type field!")
                    return
                
                recipe = cls.convert_by_type(target, recipe_type, data)
                result[recipe[0]] = recipe[1]

            output_file.write_text(json.dumps(result, indent=4), encoding="utf-8")

            print(f"[ OK ] Successfully converted {name}.")

            return True
                
        except io.UnsupportedOperation as e:
            print(f"[FAIL] {name} conversion failed from File operation error: {e}")
            return False
        except json.JSONDecodeError as e:
            print(f"[FAIL] {name} conversion failed from malformed json format: {e}")
            return False
        except NotImplementedError as e:
            print(f"[FAIL] {name} has an unknown type field: {e}")
            return False
        except ValueError as e:
            print(f"[FAIL] {name} is an incompleted recipe: {e}")
            return False
        except FileNotFoundError as e:
            print(f"[FAIL] {name} not found: {e}")
            return False
        except PermissionError as e:
            print(f"[FAIL] Cannot access {name}: {e}")
            return False
        except UnicodeDecodeError as e:
            print(f"[FAIL] Found invalid character in {name}: {e}")
            return False
        except OSError as e:
            print(f"[FAIL] OS Error at file {name}: {e}")
            return False

    @classmethod
    def convert_by_type(cls, target: Path, recipe_type: str, data: dict) -> tuple[str, dict]:
        name: str = target.name
        match (recipe_type):
            case "minecraft:crafting_shapeless":
                ingredients: list[str] = data.get("ingredients", None)
                result: dict = data.get("result", None)
                if ingredients is None or result is None:
                    raise ValueError("Missing required field(s): ingredients, result.")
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
            case _:
                raise NotImplementedError(recipe_type)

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
