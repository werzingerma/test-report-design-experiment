import json
from dataclasses import asdict

from .core import Summary


class JsonRenderer:
    def render(self, result: Summary) -> str:
        return json.dumps(asdict(result))
