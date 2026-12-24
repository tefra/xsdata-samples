from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.openlr_line_attributes import OpenlrLineAttributes
from datexii.models.point_coordinates import PointCoordinates

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrBaseReferencePoint:
    openlr_coordinates: PointCoordinates = field(
        metadata={
            "name": "openlrCoordinates",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_line_attributes: OpenlrLineAttributes = field(
        metadata={
            "name": "openlrLineAttributes",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    openlr_base_reference_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_openlrBaseReferencePointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
