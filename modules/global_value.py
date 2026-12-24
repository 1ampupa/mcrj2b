from modules.utils import Utilities

from pathlib import Path
import shutil

class GlobalValue:

    INPUT_DIR: Path = Path(".input")
    OUTPUT_DIR: Path = Path(".output")
    NAMESPACE: str = "vb"

    @classmethod
    def setup(cls) -> None :
        # input directory
        Path.mkdir(cls.INPUT_DIR, exist_ok=True)

        # output directory
        if cls.OUTPUT_DIR.is_dir() and any(cls.OUTPUT_DIR.rglob("*.json")):
            confirm: bool = Utilities.ask_confirmation(
                "Contents of the '.output' folder needs to be deleted before conversion."
            )

            if not confirm:
                raise SystemExit("Conversion cancelled by user.")
            
            for item in cls.OUTPUT_DIR.iterdir():
                if item.is_dir():
                    shutil.rmtree(item)
                else:
                    item.unlink()
        
        else:
            Path.mkdir(cls.OUTPUT_DIR, exist_ok=True)
            