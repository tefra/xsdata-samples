from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.situation_full_ref import SituationFullRef
from siri.models.situation_ref import SituationRef
from siri.models.situation_simple_ref import SituationSimpleRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NoteStructure:
    """
    DataType for a NOTICe.

    :ivar situation_ref:
    :ivar situation_simple_ref:
    :ivar situation_full_ref:
    :ivar note: Text annotation that applies to an element.
    """

    situation_ref: SituationRef | None = field(
        default=None,
        metadata={
            "name": "SituationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_simple_ref: SituationSimpleRef | None = field(
        default=None,
        metadata={
            "name": "SituationSimpleRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_full_ref: SituationFullRef | None = field(
        default=None,
        metadata={
            "name": "SituationFullRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    note: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
