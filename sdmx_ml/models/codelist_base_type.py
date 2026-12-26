from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_scheme_type import ItemSchemeType
from sdmx_ml.models.item_type import (
    Code,
    GeoFeatureSetCode,
    GeoGridCode,
)

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class CodelistBaseType(ItemSchemeType):
    """
    CodelistType defines the structure of a codelist.

    A codelist is defined as a list from which some statistical concepts
    (coded concepts) take their values.
    """

    choice: tuple[GeoGridCode | GeoFeatureSetCode | Code, ...] = field(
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
                {
                    "name": "Code",
                    "type": Code,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
