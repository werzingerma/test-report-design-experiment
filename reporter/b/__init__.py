from .core import ReportService
from .json_renderer import JsonRenderer
from .text_renderer import TextRenderer

service = ReportService()
service.register("text", TextRenderer())
service.register("json", JsonRenderer())
report = service.report
