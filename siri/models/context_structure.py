from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.actions_structure import ActionsStructure
from siri.models.country_ref_structure import CountryRefStructure
from siri.models.extensions_1 import Extensions1
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.network_context_structure import NetworkContextStructure
from siri.models.participant_ref_structure import ParticipantRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ContextStructure:
    """
    Common parameters for all SITUATIONs.

    :ivar country_ref: Reference to a Country of a Participant who
        published SITUATION.
    :ivar participant_ref: Reference to a system publishing SITUATIONs.
        If SITUATIONs from other participants are included in delivery,
        then ParticipantRef of immediate publisher must be given here.
    :ivar topographic_place_ref: Reference to a TOPOGRAPHIC PLACE
        (locality). Also Derivable from an individual StopRef.
    :ivar topographic_place_name: Name of locality in which SITUATIONs
        apply. Derivable from LocalityRef. (Unbounded since SIRI 2.0)
    :ivar default_language: Default language of text.
    :ivar network_context: Default context for common properties of
        Public Transport SITUATIONs.
    :ivar actions: Actions that apply to all SITUATIONs unless
        overridden.
    :ivar extensions:
    """

    country_ref: CountryRefStructure | None = field(
        default=None,
        metadata={
            "name": "CountryRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    participant_ref: ParticipantRefStructure = field(
        metadata={
            "name": "ParticipantRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    topographic_place_ref: str | None = field(
        default=None,
        metadata={
            "name": "TopographicPlaceRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    topographic_place_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "TopographicPlaceName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    default_language: str | None = field(
        default=None,
        metadata={
            "name": "DefaultLanguage",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    network_context: NetworkContextStructure | None = field(
        default=None,
        metadata={
            "name": "NetworkContext",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    actions: ActionsStructure | None = field(
        default=None,
        metadata={
            "name": "Actions",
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
