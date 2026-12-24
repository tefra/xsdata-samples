from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.named_area_extended import NamedAreaExtended

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class NamedAreaExtensionType:
    class Meta:
        name = "_NamedAreaExtensionType"

    named_area_extended: NamedAreaExtended | None = field(
        default=None,
        metadata={
            "name": "namedAreaExtended",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
