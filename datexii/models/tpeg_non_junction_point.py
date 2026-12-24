from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.point_coordinates import PointCoordinates
from datexii.models.tpeg_other_point_descriptor import TpegOtherPointDescriptor
from datexii.models.tpeg_point import TpegPoint

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegNonJunctionPoint(TpegPoint):
    point_coordinates: PointCoordinates = field(
        metadata={
            "name": "pointCoordinates",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    name: list[TpegOtherPointDescriptor] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "min_occurs": 1,
        },
    )
    tpeg_non_junction_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegNonJunctionPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
