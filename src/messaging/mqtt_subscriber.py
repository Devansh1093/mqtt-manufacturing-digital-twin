import json
import paho.mqtt.client as mqtt

from src.state.shared_state import factory_state
from src.database.database import insert_factory_state

def on_message(client, userdata, msg):

    payload = json.loads(msg.payload.decode())

    factory_state.clear()
    factory_state.update(payload)

    # Store in database
    insert_factory_state(payload)

    print("Twin Updated:")
    print(factory_state)

client = mqtt.Client()

client.on_message = on_message

client.connect("localhost", 1883, 60)

client.subscribe("factory/state")

client.loop_start()