import csv
import timeit
from typing import List, Dict, Tuple, Any
from BTrees.OOBTree import OOBTree


def load_data(file_path: str) -> List[Dict[str, str]]:
    data = []
    with open(file_path, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["ID"] = int(row["ID"])
            row["Price"] = float(row["Price"])
            data.append(row)
    return data


def add_item_to_tree(tree: OOBTree, item: Dict[str, str]) -> None:
    tree[item["ID"]] = {
        "Name": item["Name"],
        "Category": item["Category"],
        "Price": item["Price"]
    }


def add_item_to_dict(dictionary: Dict[str, Dict[str, str]], item: Dict[str, str]) -> None:
    dictionary[item["ID"]] = {
        "Name": item["Name"],
        "Category": item["Category"],
        "Price": item["Price"]
    }


def range_query_tree(tree: OOBTree, min_price: float, max_price: float) -> List[Tuple[int, Dict[str, str]]]:
    return list(tree.items(min=min_price, max=max_price))


def range_query_dict(dictionary: Dict[str, Any], min_price: float, max_price: float) -> List[Tuple[int, Dict[str, str]]]:
    return [item for item in dictionary.items() if min_price <= item[1]["Price"] <= max_price]

def main() -> None:
    file_path = "./generated_items_data.csv"
    items = load_data(file_path)

    tree = OOBTree()
    dictionary: Dict[str, Dict[str, str]] = {}

    for item in items:
        add_item_to_tree(tree, item)
        add_item_to_dict(dictionary, item)

    min_price = 5.0
    max_price = 150.0

    # Вимірювання часу для OOBTree
    tree_time = timeit.timeit(lambda: range_query_tree(tree, min_price, max_price), number=100)

    # Вимірювання часу для dict
    dict_time = timeit.timeit(lambda: range_query_dict(dictionary, min_price, max_price), number=100)

    print(f"Total range_query time for OOBTree: {tree_time:.6f} seconds")
    print(f"Total range_query time for Dict: {dict_time:.6f} seconds")
    
if __name__ == "__main__":
    main()
