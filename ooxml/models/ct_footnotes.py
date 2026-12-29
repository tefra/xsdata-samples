from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_ftn_edn import CtFtnEdn

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFootnotes:
    class Meta:
        name = "CT_Footnotes"

    footnote: list[CtFtnEdn] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
