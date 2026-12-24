from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.supplementary_positional_description_extended import (
    SupplementaryPositionalDescriptionExtended,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class SupplementaryPositionalDescriptionExtensionType:
    class Meta:
        name = "_SupplementaryPositionalDescriptionExtensionType"

    supplementary_positional_description_extended: (
        SupplementaryPositionalDescriptionExtended | None
    ) = field(
        default=None,
        metadata={
            "name": "supplementaryPositionalDescriptionExtended",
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
