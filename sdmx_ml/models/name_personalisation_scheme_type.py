from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_type import NamePersonalisation
from sdmx_ml.models.vtl_definition_scheme_type import VtlDefinitionSchemeType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class NamePersonalisationSchemeType(VtlDefinitionSchemeType):
    """
    NamePersonalisationSchemeType defines a set of personalisations of VTL
    standard names that are used in a set of transformations.
    """

    choice: tuple[NamePersonalisation, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "NamePersonalisation",
                    "type": NamePersonalisation,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
