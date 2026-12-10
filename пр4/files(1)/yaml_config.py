import yaml

def yaml_config(data, filename="config.yaml"):
    """pyyaml: зберігає словник у YAML і читає його назад."""
    with open(filename, "w", encoding="utf-8") as file:
        yaml.safe_dump(data, file, allow_unicode=True)
    with open(filename, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)
