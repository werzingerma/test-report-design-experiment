from .core import ReportService
from .text_renderer import TextRenderer

service = ReportService()
service.register("text", TextRenderer())
report = service.report
