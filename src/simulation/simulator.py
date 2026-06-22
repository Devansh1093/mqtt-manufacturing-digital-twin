import random

def generate_factory_state():

    state = {}

    # Product counts
    raw_material = random.randint(5, 15)

    # Machine_A state
    machine_a = random.choice(["ACTIVE", "IDLE", "FAILED"])

    state["Machine_A"] = machine_a

    # Dependency propagation
    if machine_a == "FAILED":

        state["Conveyor"] = "BLOCKED"
        state["Machine_B"] = "WAITING"

        conveyor_items = 0
        machine_b_queue = raw_material

    else:

        state["Conveyor"] = "MOVING"

        conveyor_items = random.randint(1, 5)

        state["Machine_B"] = random.choice(["ACTIVE", "IDLE"])

        machine_b_queue = random.randint(0, 5)

    # Additional metrics
    throughput = random.randint(20, 50)

    metrics = {
        "Raw Material": raw_material,
        "Conveyor Items": conveyor_items,
        "Machine_B Queue": machine_b_queue,
        "Throughput": throughput
    }

    return state, metrics