import json
import random
import time
import paho.mqtt.client as mqtt

client = mqtt.Client()

client.connect("localhost", 1883, 60)

while True:

    machine_a = random.choice(["ACTIVE", "FAILED", "IDLE"])

    if machine_a == "FAILED":

        conveyor = "BLOCKED"
        machine_b = "WAITING"

    else:

        conveyor = "MOVING"
        machine_b = random.choice(["ACTIVE", "IDLE"])

    event = {
        "Machine_A": machine_a,
        "Conveyor": conveyor,
        "Machine_B": machine_b
    }

    client.publish("factory/state", json.dumps(event))

    print("Published:", event)

    time.sleep(2)