from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_situation_element_structure import (
    AbstractSituationElementStructure,
)
from siri.models.references_structure import ReferencesStructure
from siri.models.situation_source_structure import SituationSourceStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationElementStructure(AbstractSituationElementStructure):
    """
    Type for loggable Entry.

    :ivar references: Associations with other SITUATIONs.
    :ivar source: Information about source of information, that is,
        where the agent using the capture client obtained an item of
        information, or in the case of an automated feed, an identifier
        of the specific feed. Can be used to obtain updates, verify
        details or otherwise assess relevance.
    :ivar versioned_at_time: Time at which SITUATION element was
        versioned. Once versioned, no further changes can be made.
    """

    references: ReferencesStructure | None = field(
        default=None,
        metadata={
            "name": "References",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    source: SituationSourceStructure = field(
        metadata={
            "name": "Source",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    versioned_at_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "VersionedAtTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
