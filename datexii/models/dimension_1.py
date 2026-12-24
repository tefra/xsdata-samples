from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class Dimension1:
    class Meta:
        name = "Dimension"

    length: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    width: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    height: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    usable_area: int | None = field(
        default=None,
        metadata={
            "name": "usableArea",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    dimension_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_dimensionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
