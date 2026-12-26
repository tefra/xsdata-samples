from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.degree_alter import DegreeAlter
from musicxml.models.degree_print_object import DegreePrintObject
from musicxml.models.degree_type import DegreeType
from musicxml.models.degree_value import DegreeValue


@dataclass(kw_only=True)
class Degree:
    class Meta:
        name = "degree"

    print_object: DegreePrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    degree_value: DegreeValue = field(
        metadata={
            "name": "degree-value",
            "type": "Element",
        }
    )
    degree_alter: DegreeAlter = field(
        metadata={
            "name": "degree-alter",
            "type": "Element",
        }
    )
    degree_type: DegreeType = field(
        metadata={
            "name": "degree-type",
            "type": "Element",
        }
    )
