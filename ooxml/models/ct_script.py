from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_script import StScript

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtScript:
    class Meta:
        name = "CT_Script"

    val: StScript | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
