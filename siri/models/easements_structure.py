from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.ticket_restriction_enumeration import (
    TicketRestrictionEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EasementsStructure:
    """
    Type for easement info.

    :ivar ticket_restrictions: Ticket restriction conditions in effect.
        TPEG pti table pti25.
    :ivar easement: Description of fare exceptions allowed because of
        disruption. (Unbounded since SIRI 2.0)
    :ivar easement_ref: Reference to a fare exceptions code that is
        allowed because of the disruption. An easement may relax a fare
        condition, for example "You may use your metro ticket on the
        bus', or 'You may use your bus ticket in the metro between these
        two stops'.
    """

    ticket_restrictions: TicketRestrictionEnumeration | None = field(
        default=None,
        metadata={
            "name": "TicketRestrictions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    easement: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Easement",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    easement_ref: str | None = field(
        default=None,
        metadata={
            "name": "EasementRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
