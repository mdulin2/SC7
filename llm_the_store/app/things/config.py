import json

secrets = {}
with open("secrets_config.json") as f:
    secrets = json.load(f)
