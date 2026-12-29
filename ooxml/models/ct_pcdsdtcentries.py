from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_error import CtError
from ooxml.models.ct_missing import CtMissing
from ooxml.models.ct_number import CtNumber
from ooxml.models.ct_string_3 import CtString3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPcdsdtcentries:
    class Meta:
        name = "CT_PCDSDTCEntries"

    choice: list[CtMissing | CtNumber | CtError | CtString3] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "m",
                    "type": CtMissing,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "n",
                    "type": CtNumber,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "e",
                    "type": CtError,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "s",
                    "type": CtString3,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
            ),
            "min_occurs": 1,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
