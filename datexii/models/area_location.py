from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_carea import AlertCArea
from datexii.models.area_places_enum_2 import AreaPlacesEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.gml_multi_polygon import GmlMultiPolygon
from datexii.models.location import Location
from datexii.models.named_area import NamedArea
from datexii.models.openlr_area_location_reference import (
    OpenlrAreaLocationReference,
)
from datexii.models.tpeg_area_location import TpegAreaLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AreaLocation(Location):
    areas_at_which_applicable: AreaPlacesEnum2 | None = field(
        default=None,
        metadata={
            "name": "areasAtWhichApplicable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    alert_carea: list[AlertCArea] = field(
        default_factory=list,
        metadata={
            "name": "alertCArea",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    tpeg_area_location: TpegAreaLocation | None = field(
        default=None,
        metadata={
            "name": "tpegAreaLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    named_area: NamedArea | None = field(
        default=None,
        metadata={
            "name": "namedArea",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    gml_multi_polygon: GmlMultiPolygon | None = field(
        default=None,
        metadata={
            "name": "gmlMultiPolygon",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    openlr_area_location_reference: OpenlrAreaLocationReference | None = field(
        default=None,
        metadata={
            "name": "openlrAreaLocationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    area_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_areaLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
