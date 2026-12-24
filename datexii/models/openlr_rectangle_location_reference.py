from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_area_location_reference import (
    OpenlrAreaLocationReference,
)
from datexii.models.openlr_rectangle import OpenlrRectangle

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrRectangleLocationReference(OpenlrAreaLocationReference):
    openlr_rectangle: OpenlrRectangle = field(
        metadata={
            "name": "openlrRectangle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_rectangle_location_reference_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_openlrRectangleLocationReferenceExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            },
        )
    )
