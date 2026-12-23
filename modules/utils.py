class Utilities:

    @staticmethod
    def askConfirmation(prompt: str) -> bool :
        print(prompt)
        answer: str = input("Do you wish to continue? (Y/n): ")
        return answer.strip().lower() == "y"
