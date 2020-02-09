import itertools

from ..parse import BiSLists, PriorityList


def render(bis_lists: BiSLists, item_priorities: PriorityList):
    for item_id, priority in item_priorities.items():
        print(f'MediBiS:BISitem("{item_id}", "{priority}", "Priority:", "")')

    for item in itertools.chain.from_iterable(bis_lists.values()):
        try:
            spec, klass = item["class"].split()  # 'Holy Priest' -> 'Holy', 'Priest'
        except ValueError:
            spec, klass = None, item["class"]
        print(
            f'MediBiS:BISitem('
            f'"{item["Item ID"]}",'
            f'"{klass}",'
            f'"{" ".join(filter(None, (item["Spec"], spec)))}",'
            f'"{item["Comment"]}"'
            f')')
