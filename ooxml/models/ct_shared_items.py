from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from ooxml.models.ct_boolean_3 import CtBoolean3
from ooxml.models.ct_date_time import CtDateTime
from ooxml.models.ct_error import CtError
from ooxml.models.ct_missing import CtMissing
from ooxml.models.ct_number import CtNumber
from ooxml.models.ct_string_3 import CtString3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSharedItems:
    class Meta:
        name = "CT_SharedItems"

    choice: list[
        CtMissing | CtNumber | CtBoolean3 | CtError | CtString3 | CtDateTime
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
            ),
        },
    )
    contains_semi_mixed_types: bool = field(
        default=True,
        metadata={
            "name": "containsSemiMixedTypes",
            "type": "Attribute",
        },
    )
    contains_non_date: bool = field(
        default=True,
        metadata={
            "name": "containsNonDate",
            "type": "Attribute",
        },
    )
    contains_date: bool = field(
        default=False,
        metadata={
            "name": "containsDate",
            "type": "Attribute",
        },
    )
    contains_string: bool = field(
        default=True,
        metadata={
            "name": "containsString",
            "type": "Attribute",
        },
    )
    contains_blank: bool = field(
        default=False,
        metadata={
            "name": "containsBlank",
            "type": "Attribute",
        },
    )
    contains_mixed_types: bool = field(
        default=False,
        metadata={
            "name": "containsMixedTypes",
            "type": "Attribute",
        },
    )
    contains_number: bool = field(
        default=False,
        metadata={
            "name": "containsNumber",
            "type": "Attribute",
        },
    )
    contains_integer: bool = field(
        default=False,
        metadata={
            "name": "containsInteger",
            "type": "Attribute",
        },
    )
    min_value: float | None = field(
        default=None,
        metadata={
            "name": "minValue",
            "type": "Attribute",
        },
    )
    max_value: float | None = field(
        default=None,
        metadata={
            "name": "maxValue",
            "type": "Attribute",
        },
    )
    min_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "minDate",
            "type": "Attribute",
        },
    )
    max_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "maxDate",
            "type": "Attribute",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    long_text: bool = field(
        default=False,
        metadata={
            "name": "longText",
            "type": "Attribute",
        },
    )
