from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.codelist_type import CodelistType
from sdmx_ml.models.item_type import (
    GeoFeatureSetCode,
    GeoGridCode,
)

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class GeoCodelistBaseType(CodelistType):
    """
    GeoCodelistBaseType is an abstract base refinement of a codelist that
    restricts the cods to be derived from the abstract GeoRefCode.
    """

    choice: tuple[GeoGridCode | GeoFeatureSetCode, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "GeoGridCode",
                    "type": GeoGridCode,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
                {
                    "name": "GeoFeatureSetCode",
                    "type": GeoFeatureSetCode,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
