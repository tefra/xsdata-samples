from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_scheme_type import ItemSchemeType
from sdmx_ml.models.item_type import VtlMapping

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class VtlMappingSchemeType(ItemSchemeType):
    """
    VtlMappingSchemeType defines a set of mappings between SDMX and VTL.
    """

    choice: tuple[VtlMapping, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "VtlMapping",
                    "type": VtlMapping,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
