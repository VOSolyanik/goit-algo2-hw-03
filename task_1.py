import networkx as nx
from typing import Dict, Tuple, List

def build_graph() -> nx.DiGraph:
    G = nx.DiGraph()
    edges = [
        ("Термінал 1", "Склад 1", 25),
        ("Термінал 1", "Склад 2", 20),
        ("Термінал 1", "Склад 3", 15),
        ("Термінал 2", "Склад 3", 15),
        ("Термінал 2", "Склад 4", 30),
        ("Термінал 2", "Склад 2", 10),
        ("Склад 1", "Магазин 1", 15),
        ("Склад 1", "Магазин 2", 10),
        ("Склад 1", "Магазин 3", 20),
        ("Склад 2", "Магазин 4", 15),
        ("Склад 2", "Магазин 5", 10),
        ("Склад 2", "Магазин 6", 25),
        ("Склад 3", "Магазин 7", 20),
        ("Склад 3", "Магазин 8", 15),
        ("Склад 3", "Магазин 9", 10),
        ("Склад 4", "Магазин 10", 20),
        ("Склад 4", "Магазин 11", 10),
        ("Склад 4", "Магазин 12", 15),
        ("Склад 4", "Магазин 13", 5),
        ("Склад 4", "Магазин 14", 10),
    ]
    for u, v, capacity in edges:
        G.add_edge(u, v, capacity=capacity)
    return G

def compute_max_flow(G: nx.DiGraph, sources: List[str], sinks: List[str]) -> Tuple[int, Dict[str, Dict[str, int]]]:
    """
    Обчислює максимальний потік (Едмондс–Карп) через super-source/super-sink.
    """
    super_source, super_sink = "Джерело", "Стік"

    # обмежимо постачання терміналів їхньою сумою вихідних ребер
    for source in sources:
        G.add_edge(super_source, source, capacity=float('inf'))

    for sink in sinks:
        G.add_edge(sink, super_sink, capacity=float('inf'))

    flow_value, flow_dict = nx.maximum_flow(
        G, super_source, super_sink, flow_func=nx.algorithms.flow.edmonds_karp
    )

    # прибираємо технічні вузли, щоб у flow_dict лишилися тільки “реальні” ребра
    G.remove_node(super_source)
    G.remove_node(super_sink)

    return flow_value, flow_dict

def calculate_terminal_to_store_flows(
    flow_dict: Dict[str, Dict[str, int]],
    sources: List[str],
    intermediate_nodes: List[str],
    sinks: List[str],
    G: nx.DiGraph,
) -> Dict[Tuple[str, str], int]:
    terminal_to_store_flows = {}
    for source in sources:
        for sink in sinks:
            connected = any(G.has_edge(source, w) and G.has_edge(w, sink) for w in intermediate_nodes)
            if not connected:
                continue  # пропускаємо НЕ зв'язані пари
            
            total_flow = 0
            for intermediate in intermediate_nodes:
                flow_to_intermediate = flow_dict.get(source, {}).get(intermediate, 0)
                flow_from_intermediate = flow_dict.get(intermediate, {}).get(sink, 0)
                total_flow += min(flow_to_intermediate, flow_from_intermediate)
            terminal_to_store_flows[(source, sink)] = total_flow
    return terminal_to_store_flows

def print_flow_table(terminal_to_store_flows):
    print("| Термінал   | Магазин    | Фактичний Потік (одиниць) |")
    print("| ---------- | ---------- | ------------------------- |")
    for (source, sink), flow in terminal_to_store_flows.items():
        print(f"| {source:<10} | {sink:<10} | {flow:<25} |")


def main() -> None:
    G = build_graph()
    sources = ["Термінал 1", "Термінал 2"]
    intermediate_nodes = [f"Склад {i}" for i in range(1, 5)]
    sinks = [f"Магазин {i}" for i in range(1, 15)]

    max_flow, flow_distribution = compute_max_flow(G, sources, sinks)
    print(f"Максимальний потік через всю мережу: {max_flow}\n")
    
    print("Розподіл потоку по ребрах:")
    for u, flows in flow_distribution.items():
        for v, flow in flows.items():
            print(f"  {u} -> {v}: {flow}")
    
    terminal_to_store = calculate_terminal_to_store_flows(
        flow_distribution, sources, intermediate_nodes, sinks, G
    )
    print("\nТаблиця потоків між терміналами та магазинами:")
    print_flow_table(terminal_to_store)

if __name__ == "__main__":
    main()
