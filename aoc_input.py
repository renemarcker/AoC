from pathlib import Path
from typing import List, Callable, Any

class AOCInput:
    def __init__(self, day: int, year: int = None, base_path: str = "inputs"):
        self.day = day
        self.year = year
        self.base_path = Path(base_path)

    def _path(self, variant: str = None) -> Path:
        year_folder = self.base_path / str(self.year) if self.year else self.base_path

        if variant is None:
            filename = f"day{self.day:02}.txt"
        else:
            filename = f"day{self.day:02}.{variant}.txt"

        file_path = year_folder / filename

        if not file_path.exists():
            raise FileNotFoundError(f"Input file not found: {file_path}")
        return file_path

    def _load(self, variant: str = None) -> str:
        return self._path(variant).read_text().rstrip("\n")

    # ---------- Public Helpers ----------
    # Whole input as a single string
    def raw(self, example: int | None = None) -> str:
        if example is not None:
            variant = "example" if example == 1 else f"example{example}"
            return self._load(variant)
        return self._load()
    
    # list of strings, one per line
    def lines(self, example: int | None = None) -> List[str]:
        return self.raw(example).splitlines()

    #list of ints, one per line
    def ints(self, example: int | None = None) -> List[int]:
        return [int(x) for x in self.lines(example)]

    #list of string blocks separated by blank lines
    def split(self, separator="\n\n", example: int | None = None) -> List[str]:
        return self.raw(example).split(separator)

    # lifst of custom parsed objects
    def tokenize(self, func: Callable[[str], Any], example: int | None = None) -> List[Any]:
        return [func(line) for line in self.lines(example)]