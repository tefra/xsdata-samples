from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_type import CustomType
from sdmx_ml.models.vtl_definition_scheme_type import VtlDefinitionSchemeType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class CustomTypeSchemeType(VtlDefinitionSchemeType):
    """
    CustomTypeSchemeType defines a collection of custom types that are used
    in transformations.
    """

    choice: tuple[CustomType, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CustomType",
                    "type": CustomType,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
