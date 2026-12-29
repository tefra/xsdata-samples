from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_mcpr import CtMcpr

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtMc:
    class Meta:
        name = "CT_MC"

    mc_pr: CtMcpr | None = field(
        default=None,
        metadata={
            "name": "mcPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
