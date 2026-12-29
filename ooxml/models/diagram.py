from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_diagram import CtDiagram

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class Diagram(CtDiagram):
    class Meta:
        name = "diagram"
        namespace = "urn:schemas-microsoft-com:office:office"
