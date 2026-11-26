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
            value = os.environ.get(secret_name)

            if value is None:
                raise ValueError(f"Secret not found: {secret_name}")

            return value

    return data


with open("config.yml", "r") as file:
    config = yaml.safe_load(file)

config = resolve_secrets(config)

# Guardar outputs de GitHub Actions
with open(os.environ["GITHUB_OUTPUT"], "a") as output:
    for app_name, app_data in config["applications"].items():
        dmgr = app_data["dmgr"]

        for key, value in dmgr.items():
            output_name = f"{app_name}_dmgr_{key}"
            output.write(f"{output_name}={value}\n")

print("WAS configuration resolved successfully")