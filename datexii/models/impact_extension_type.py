from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.impact_extended_urban import ImpactExtendedUrban

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class ImpactExtensionType:
    class Meta:
        name = "_ImpactExtensionType"

    impact_extended_urban: ImpactExtendedUrban | None = field(
        default=None,
        metadata={
            "name": "impactExtendedUrban",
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
