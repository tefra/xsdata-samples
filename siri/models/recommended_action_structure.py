from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_1 import Extensions1
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.type_of_value_ref_structure import TypeOfValueRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class RecommendedActionStructure:
    """
    Description of the recommended action for passengers on how to deal
    with changes, for example of the TRAIN formation.

    :ivar type_of_action_ref: Type of the recommendation, e.g.
        'unknown', 'replacement' or 'otherRoute'.
    :ivar description: Description of the recommended action in natural
        language.
    :ivar extensions:
    """

    type_of_action_ref: TypeOfValueRefStructure = field(
        metadata={
            "name": "TypeOfActionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    description: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
