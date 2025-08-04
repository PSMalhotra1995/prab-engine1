import yaml

class RulesConfig:
    @staticmethod
    def load_from_file(path):
        with open(path, 'r') as f:
            return yaml.safe_load(f)
