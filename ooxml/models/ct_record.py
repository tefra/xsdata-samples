from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_boolean_3 import CtBoolean3
from ooxml.models.ct_date_time import CtDateTime
from ooxml.models.ct_error import CtError
from ooxml.models.ct_index import CtIndex
from ooxml.models.ct_missing import CtMissing
from ooxml.models.ct_number import CtNumber
from ooxml.models.ct_string_3 import CtString3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRecord:
    class Meta:
        name = "CT_Record"

    choice: list[
        CtMissing
        | CtNumber
        | CtBoolean3
        | CtError
        | CtString3
        | CtDateTime
        | CtIndex
    ] = field(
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
                    "name": "b",
                    "type": CtBoolean3,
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
                {
                    "name": "d",
                    "type": CtDateTime,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "x",
                    "type": CtIndex,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
            ),
            "min_occurs": 1,
        },
    )
