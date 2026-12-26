from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.geo_codelist_type import GeoCodelistType
from sdmx_ml.models.geo_codelist_type_type import GeoCodelistTypeType
from sdmx_ml.models.item_type import GeoGridCode

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class GeoGridCodelistBaseType(GeoCodelistType):
    """
    GeoGridCodelistBaseType is the abstract base refinement for a
    geographic grid codelist.
    """

    choice: tuple[GeoGridCode, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "GeoGridCode",
                    "type": GeoGridCode,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
    geo_type: GeoCodelistTypeType = field(
        init=False,
        default=GeoCodelistTypeType.GEO_GRID_CODELIST,
        metadata={
            "name": "geoType",
            "type": "Attribute",
            "required": True,
        },
    )
