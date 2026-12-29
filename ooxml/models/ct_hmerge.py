from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_merge import StMerge

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtHmerge:
    class Meta:
        name = "CT_HMerge"

    val: StMerge | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
