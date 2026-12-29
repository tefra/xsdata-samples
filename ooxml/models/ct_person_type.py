from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
)


@dataclass(kw_only=True)
class CtPersonType:
    class Meta:
        name = "CT_PersonType"

    last: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Last",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
        },
    )
    first: list[str] = field(
        default_factory=list,
        metadata={
            "name": "First",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
        },
    )
    middle: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Middle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/bibliography",
        },
    )
