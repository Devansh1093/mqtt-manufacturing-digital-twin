import networkx as nx
import matplotlib.pyplot as plt
import streamlit as st
def create_factory_graph(factory_state):

    G = nx.DiGraph()

    # Add nodes
    for machine in factory_state.keys():
        G.add_node(machine)

    # Add manufacturing flow edges
    G.add_edge("Machine_A", "Conveyor")
    G.add_edge("Conveyor", "Machine_B")

    # Node colors based on state
    color_map = []

    for machine, state in factory_state.items():

        if state in ["ACTIVE", "MOVING"]:
            color_map.append("green")

        elif state in ["FAILED", "BLOCKED"]:
            color_map.append("red")

        elif state in ["WAITING"]:
            color_map.append("yellow")

        else:
            color_map.append("gray")

    
    fig, ax = plt.subplots(figsize=(8, 4))

    pos = {
        "Machine_A": (0, 0),
        "Conveyor": (1, 0),
        "Machine_B": (2, 0)
    }

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=color_map,
        node_size=3000,
        font_size=10,
        font_weight='bold',
        arrows=True,
        ax=ax
    )

    return fig