from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.point_coordinates import PointCoordinates
from datexii.models.tpeg_ilc_point_descriptor import TpegIlcPointDescriptor
from datexii.models.tpeg_junction_point_descriptor import (
    TpegJunctionPointDescriptor,
)
from datexii.models.tpeg_other_point_descriptor import TpegOtherPointDescriptor
from datexii.models.tpeg_point import TpegPoint

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegJunction(TpegPoint):
    point_coordinates: PointCoordinates = field(
        metadata={
            "name": "pointCoordinates",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    name: TpegJunctionPointDescriptor | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    ilc: list[TpegIlcPointDescriptor] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "min_occurs": 1,
            "max_occurs": 3,
        },
    )
    other_name: list[TpegOtherPointDescriptor] = field(
        default_factory=list,
        metadata={
            "name": "otherName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    tpeg_junction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tpegJunctionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
