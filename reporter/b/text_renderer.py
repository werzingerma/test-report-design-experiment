from .core import Summary


class TextRenderer:
    def render(self, result: Summary) -> str:
        return f"{result.status} p={result.passed} f={result.failed} s={result.skipped}"
