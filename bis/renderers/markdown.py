import itertools
from collections import defaultdict

from tabulate import tabulate

from .. import util
from ..parse import BiSLists, PriorityList, BiSList


def render_bis_list(bis_list: BiSList):
    table = []
    for slot_name, slot_items in itertools.groupby(bis_list, key=lambda x: x["Slot"]):
        for i, item in enumerate(slot_items):
            table.append({
                "Slot": item["Slot"] if i == 0 else "",  # only show slot name for the first item in slot
                "Spec": item["Spec"],
                "Item Name": util.wowhead_link(item["Item Name"], item["Item ID"]),
                "Source": item["Source"],
                "Comment": item["Comment"],
            })
    return tabulate(table, headers="keys", tablefmt="github")


def render_master_list(bis_lists: BiSLists, item_priorities: PriorityList):
    all_items = defaultdict(list)
    for item in itertools.chain.from_iterable(bis_lists.values()):
        all_items[item["Item Name"]].append(item)
    table = []
    for item_name, items in all_items.items():
        table.append({
            "Item Name": util.wowhead_link(item_name, items[0]["Item ID"]),
            "Source": items[0]["Source"],
            "Classes": ", ".join(sorted({
                " ".join(filter(None, (i["Spec"], i["class"]))) + ("\\*" if "preference" in i["Comment"].lower() else "")
                for i in items
            })),
            "Priority": item_priorities.get(items[0]["Item ID"])
        })
    return tabulate(sorted(table, key=lambda x: x["Item Name"]), headers="keys", tablefmt="github")


def render(bis_lists: BiSLists, item_priorities: PriorityList):
    print("# Master List")
    print(render_master_list(bis_lists, item_priorities))
    print(
        "*The best-in-slot status of the item is preference based, and it should therefore not be forced to players "
        "who are pursuing a different build."
    )
    print()
    print("---")
    for class_name, bis_items in bis_lists.items():
        print()
        print(f"# {class_name}")
        print(render_bis_list(bis_items))
