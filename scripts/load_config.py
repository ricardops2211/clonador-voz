import os
import re
import yaml

def resolve_secrets(data):
    if isinstance(data, dict):
        return {
            key: resolve_secrets(value)
            for key, value in data.items()
        }

    if isinstance(data, list):
        return [resolve_secrets(value) for value in data]

    if isinstance(data, str):
        match = re.fullmatch(r"\$\{([A-Z0-9_]+)\}", data)

        if match:
            secret_name = match.group(1)
            return os.environ[secret_name]

    return data


with open("config.yml", "r") as file:
    config = yaml.safe_load(file)

config = resolve_secrets(config)

print("Configuration loaded successfully")