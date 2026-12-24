from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrAreaLocationReference:
    openlr_area_location_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrAreaLocationReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
