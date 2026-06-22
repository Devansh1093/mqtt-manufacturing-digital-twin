import streamlit as st
import pandas as pd

from streamlit_autorefresh import st_autorefresh

from src.messaging.mqtt_subscriber import *
from src.state.shared_state import factory_state

from src.graph.graph_model import create_factory_graph

# Auto refresh every 2 sec
st_autorefresh(interval=2000, key="factory_refresh")

st.title("MQTT-Based Manufacturing Digital Twin")

# If no MQTT data yet
if not factory_state:

    st.warning("Waiting for factory MQTT data...")

else:

    # State colors
    state_colors = {
        "ACTIVE": "🟢",
        "IDLE": "⚪",
        "FAILED": "🔴",
        "MOVING": "🟢",
        "BLOCKED": "🔴",
        "WAITING": "🟡"
    }

    # Build table
    machines = []
    states = []

    for machine, state in factory_state.items():

        machines.append(machine)
        states.append(f"{state_colors.get(state, '')} {state}")

    df = pd.DataFrame({
        "Machine": machines,
        "State": states
    })

    st.subheader("Live Factory State")
    st.table(df)

    # Graph
    st.subheader("Factory Flow Graph")

    fig = create_factory_graph(factory_state)

    st.pyplot(fig)

    st.success("Digital Twin synchronized via MQTT")