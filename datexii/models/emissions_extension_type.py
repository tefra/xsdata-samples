from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.emissions_extension import EmissionsExtension

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class EmissionsExtensionType:
    class Meta:
        name = "_EmissionsExtensionType"

    emissions_extension: EmissionsExtension | None = field(
        default=None,
        metadata={
            "name": "emissionsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    other_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##other",
        },
    )
