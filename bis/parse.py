import csv
from pathlib import Path
from typing import Dict, List

BiSList = List[Dict[str, str]]
BiSLists = Dict[str, BiSList]
PriorityList = Dict[str, str]


def read_csv(csv_file: Path):
    with csv_file.open() as file:
        dialect = csv.Sniffer().sniff(file.read(1024))
        file.seek(0)
        return list(csv.DictReader(file, dialect=dialect))


def bis_lists(lists_path: Path) -> BiSLists:
    lists = {}
    for csv_file in sorted(lists_path.glob("[!_]*.csv")):
        class_name = " ".join(reversed(csv_file.stem.split("_")))  # 'Priest_Holy.csv' -> 'Holy Priest'
        lists[class_name] = list({**l, "class": class_name} for l in read_csv(csv_file))
    return lists


def priorities(priority_csv: Path) -> PriorityList:
    try:
        return {x["Item ID"]: x["Priority"] for x in read_csv(priority_csv)}
    except IndexError:
        return {}
