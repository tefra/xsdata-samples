from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.gml_polygon import GmlPolygon
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class GmlMultiPolygon:
    gml_area_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "gmlAreaName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    gml_polygon: list[GmlPolygon] = field(
        default_factory=list,
        metadata={
            "name": "gmlPolygon",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "min_occurs": 1,
        },
    )
    gml_multi_polygon_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_gmlMultiPolygonExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
