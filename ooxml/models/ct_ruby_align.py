from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ruby_align import StRubyAlign

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtRubyAlign:
    class Meta:
        name = "CT_RubyAlign"

    val: StRubyAlign = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
