from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.accident_extended_urban import AccidentExtendedUrban

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class AccidentExtensionType:
    class Meta:
        name = "_AccidentExtensionType"

    accident_extended_urban: AccidentExtendedUrban | None = field(
        default=None,
        metadata={
            "name": "accidentExtendedUrban",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
