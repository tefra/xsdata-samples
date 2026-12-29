from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_break_bin_sub import StBreakBinSub

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtBreakBinSub:
    class Meta:
        name = "CT_BreakBinSub"

    val: StBreakBinSub | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
