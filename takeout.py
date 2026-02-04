import os
import json
from zipfile import ZipFile


def parse_takeout(path: str) -> list:
    all_file_data = []

    with ZipFile(path) as zip:
        for file in zip.namelist():
            _, file_ext = os.path.splitext(file)
            if file_ext != ".json":
                continue

            with zip.open(file) as f:
                data = json.load(f)
                all_file_data.append(data)

    return all_file_data
