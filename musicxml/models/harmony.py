from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.bass import Bass
from musicxml.models.degree import Degree
from musicxml.models.footnote import Footnote
from musicxml.models.frame import Frame
from musicxml.models.function import Function
from musicxml.models.harmony_arrangement import HarmonyArrangement
from musicxml.models.harmony_placement import HarmonyPlacement
from musicxml.models.harmony_print_frame import HarmonyPrintFrame
from musicxml.models.harmony_print_object import HarmonyPrintObject
from musicxml.models.harmony_system import HarmonySystem
from musicxml.models.harmony_type import HarmonyType
from musicxml.models.inversion import Inversion
from musicxml.models.kind import Kind
from musicxml.models.level import Level
from musicxml.models.numeral import Numeral
from musicxml.models.offset import Offset
from musicxml.models.root import Root
from musicxml.models.staff import Staff


@dataclass(kw_only=True)
class Harmony:
    class Meta:
        name = "harmony"

    type_value: HarmonyType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    system: HarmonySystem | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    placement: HarmonyPlacement | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    font_weight: str | None = field(
        default=None,
        metadata={
            "name": "font-weight",
            "type": "Attribute",
        },
    )
    font_size: str | None = field(
        default=None,
        metadata={
            "name": "font-size",
            "type": "Attribute",
        },
    )
    font_style: str | None = field(
        default=None,
        metadata={
            "name": "font-style",
            "type": "Attribute",
        },
    )
    font_family: str | None = field(
        default=None,
        metadata={
            "name": "font-family",
            "type": "Attribute",
        },
    )
    relative_y: str | None = field(
        default=None,
        metadata={
            "name": "relative-y",
            "type": "Attribute",
        },
    )
    relative_x: str | None = field(
        default=None,
        metadata={
            "name": "relative-x",
            "type": "Attribute",
        },
    )
    default_y: str | None = field(
        default=None,
        metadata={
            "name": "default-y",
            "type": "Attribute",
        },
    )
    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    arrangement: HarmonyArrangement | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    print_frame: HarmonyPrintFrame | None = field(
        default=None,
        metadata={
            "name": "print-frame",
            "type": "Attribute",
        },
    )
    print_object: HarmonyPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    choice: list[
        Root | Numeral | Function | Kind | Inversion | Bass | Degree
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "root",
                    "type": Root,
                },
                {
                    "name": "numeral",
                    "type": Numeral,
                },
                {
                    "name": "function",
                    "type": Function,
                },
                {
                    "name": "kind",
                    "type": Kind,
                },
                {
                    "name": "inversion",
                    "type": Inversion,
                },
                {
                    "name": "bass",
                    "type": Bass,
                },
                {
                    "name": "degree",
                    "type": Degree,
                },
            ),
            "min_occurs": 2,
        },
    )
    frame: Frame | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    offset: Offset | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    footnote: Footnote | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    level: Level | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    staff: Staff | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
