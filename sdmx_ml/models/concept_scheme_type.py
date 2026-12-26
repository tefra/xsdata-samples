from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_scheme_type import ItemSchemeType
from sdmx_ml.models.item_type import Concept

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class ConceptSchemeType(ItemSchemeType):
    """
    ConceptSchemeType describes the structure of a concept scheme.

    A concept scheme is the descriptive information for an arrangement or
    division of concepts into groups based on characteristics, which the
    objects have in common. It contains a collection of concept
    definitions, that may be arranged in simple hierarchies.
    """

    choice: tuple[Concept, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Concept",
                    "type": Concept,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
