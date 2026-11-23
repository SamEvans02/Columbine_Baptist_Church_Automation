import obsws_python as obs

# Connect to OBS WebSocket
client = obs.ReqClient(host='localhost', port=4455, password="password")

# Switch to the desired scene collection (must match the exact name in OBS)
client.set_current_scene_collection("Sunday Morning Church Services")
