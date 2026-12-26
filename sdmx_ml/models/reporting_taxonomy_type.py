from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_scheme_type import ItemSchemeType
from sdmx_ml.models.item_type import ReportingCategory

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class ReportingTaxonomyType(ItemSchemeType):
    """
    ReportingTaxonomyType describes the structure of a reporting taxonomy,
    which is a scheme which defines the composition structure of a data
    report where each component can be described by an independent
    structure or structure usage description.
    """

    choice: tuple[ReportingCategory, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ReportingCategory",
                    "type": ReportingCategory,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
