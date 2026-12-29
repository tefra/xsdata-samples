from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_top_bot import StTopBot

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtTopBot:
    class Meta:
        name = "CT_TopBot"

    val: StTopBot = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
