from pathlib import Path


def count_files(folder):

    total = 0

    for item in Path(folder).rglob("*"):

        if item.is_file():

            total += 1

    return total