from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_textbox_tight_wrap import StTextboxTightWrap

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTextboxTightWrap:
    class Meta:
        name = "CT_TextboxTightWrap"

    val: StTextboxTightWrap = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
