from .core import ReportService
from .json_renderer import JsonRenderer
from .markdown_renderer import MarkdownRenderer
from .text_renderer import TextRenderer

service = ReportService()
service.register("text", TextRenderer())
service.register("json", JsonRenderer())
service.register("markdown", MarkdownRenderer())
report = service.report
