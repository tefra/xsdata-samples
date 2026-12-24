from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_base_reference_point import OpenlrBaseReferencePoint

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrLastLocationReferencePoint(OpenlrBaseReferencePoint):
    openlr_last_location_reference_point_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_openlrLastLocationReferencePointExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            },
        )
    )
