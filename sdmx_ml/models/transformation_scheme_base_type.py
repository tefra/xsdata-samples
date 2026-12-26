from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_type import Transformation
from sdmx_ml.models.vtl_definition_scheme_type import VtlDefinitionSchemeType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class TransformationSchemeBaseType(VtlDefinitionSchemeType):
    """
    TransformationSchemeBaseType is an abstract base type for the
    TransformationSchemeType.

    It restricts the item types to be only transformations.
    """

    choice: tuple[Transformation, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Transformation",
                    "type": Transformation,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
