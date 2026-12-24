import time
from pathlib import Path

from modules.global_value import GlobalValue
from modules.conversion import Conversion

print("Welcome to mcrj2b.")

GlobalValue.setup()

contents: list[Path] = Conversion.get_contents(GlobalValue.INPUT_DIR)

if (len(contents) == 0):
    print("There's no .json file in the .input folder!")
    input("Press return to exit.")
    exit()

success_count = 0
start = time.perf_counter()

for item in contents:
    success = Conversion.try_convert(item)
    if success: success_count += 1

elapsed = (time.perf_counter() - start) * 1000

print(f"[INFO] Conversion completed! Took {elapsed:.2f} ms")
print(f"[INFO] Summary\nTotal: {len(contents)} file(s)\nSuccess: {success_count} Failed: {len(contents) - success_count}")
input("Press enter to exit.")
