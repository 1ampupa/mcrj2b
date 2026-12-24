class Utilities:

    @staticmethod
    def ask_confirmation(prompt: str) -> bool :
        print(prompt)
        answer: str = input("Do you wish to continue? (y/N): ")
        return answer.strip().lower() == "y"

    @staticmethod
    def resolve_item_reference(target: str) -> dict[str, str]:
        if (target.startswith("#")):
            return({"tag": target.removeprefix("#")})
        return({"item": target})

    @staticmethod
    def get_item_result(result: dict) -> dict :
        item: str | None = result.get("id", None)
        count: int = result.get("count", 1)
        if item is None:
            raise ValueError("Missing 'id' field in 'result' field.")
        converted: dict = {
            "item": item,
            "count": count
        }

        return converted
