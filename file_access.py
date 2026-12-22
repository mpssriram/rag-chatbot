# System Imports
import pathlib as pl

# Module Imports
import config as cfg


class FileAccess:

    def __init__(self, file_name: str):
        self.file_name = file_name


    def is_allowed_path(self, file_path):
        "Verifies if a path is valid inside the Allowed Paths"
        file_path = pl.Path(file_path).resolve()

        for allowed in cfg.PDF_ALLOWED_PATHS:
            allowed = pl.Path(allowed).resolve()

            try:
                file_path.relative_to(allowed)
                return True
            except ValueError:
                continue

        return False


    def find_file(self):
        " helps in finding files in the laptop"
        matches = []

        for directory in cfg.PDF_ALLOWED_PATHS:
            root = pl.Path(directory)

            if not root.exists():
                continue

            for path in root.rglob("*"):

                if (
                    path.is_file()
                    and path.name.lower() == self.file_name.lower()
                ):
                    matches.append(str(path.resolve()))
        if matches:

            return matches
        else:
            return "File does not exist in allowed paths"


if __name__ == "__main__":
    file_name = input("Enter the file name to search: ")
    file_access = FileAccess(file_name)
    found_files = file_access.find_file()


    if found_files:
        print("Found files:")
        for file in found_files:
            print(file)
    else:
        print("No files found.")
