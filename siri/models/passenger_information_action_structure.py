from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.entry_qualifier_structure import EntryQualifierStructure
from siri.models.half_open_timestamp_output_range_structure import (
    HalfOpenTimestampOutputRangeStructure,
)
from siri.models.organisation_ref_structure import OrganisationRefStructure
from siri.models.parameterised_action_structure import (
    ParameterisedActionStructure,
)
from siri.models.participant_ref_structure import ParticipantRefStructure
from siri.models.perspective_enumeration import PerspectiveEnumeration
from siri.models.situation_version import SituationVersion
from siri.models.textual_content_structure import TextualContentStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class PassengerInformationActionStructure(ParameterisedActionStructure):
    """
    :ivar action_ref: Reference to the action number within the incident
        concept.
    :ivar period: Period restricts the applicability of a
        PassengerInformationAction to a specific sub-range of the
        enclosing ValidityPeriod on PtSituationElement level. In
        particular when using the Perspective 'whilePlanningTrip', a
        single ValidityPeriod at PtSituationElement level may be
        insufficient to ensure correct selection of the actually
        affected journeys in a journey planning context. This applies
        whenever a PassengerInformationAction is intended to be
        effective only during certain parts of the overall SITUATION
        duration or validity (e.g. time-of-day–dependent passenger
        information). Period SHALL ONLY be used when a single
        ValidityPeriod is insufficient to differentiate the
        applicability of multiple actions. Period MUST always be a
        strict subset of the enclosing ValidityPeriod and MUST NOT start
        earlier or end later. For PassengerInformationActions with
        Perspective 'atStopPoint' and/or 'onBoardVehicle', Period has no
        meaning and SHALL NOT be used. If omitted, then the
        ValidityPeriods on PtSituationElement level apply.
    :ivar recorded_at_time: The time of the last update. This must be
        the timestamp of the original data source and not that of an
        intermediate system, such as a data hub. This timestamp has to
        be changed by the source system with every update.
    :ivar version: The monotonically increasing version of the passenger
        information instance. If absent, is the same version as the
        enclosing Situation
    :ivar source_ref: The system which created this passenger
        information. If absent, the same system as the
        PtSituationElement.ParticipantRef.
    :ivar owner_ref: The organisation which owns this passenger
        information.
    :ivar perspective: Perspective of the passenger, e.g. general,
        vehicleJourney, stopPoint.
    :ivar action_priority: Prioritises a passenger information action
        from the information owner's point of view, e.g. suitable for
        sorting or hiding individual passenger information actions. 1 =
        highest priority.
    :ivar action_is_closing: ActionIsClosing 'true' signals to the
        consuming system that the corresponding TextualContent informs
        passengers about a normalisation. Consequently, the consuming
        system will display a specific symbol, understood by passengers
        as "traffic is normalizing" or "restrictions are lifted", in
        combination with the TextualContent of this action. Actions
        corresponding to a normalisation of traffic typically have a
        lower display priority than other actions, i.e., should be
        displayed only if enough space is available. By default, an
        action does not correspond to a normalisation, i.e., has
        ActionIsClosing 'false'.
    :ivar textual_content: The actual, structured passenger information
        for a specific TextualContentSize.
    """

    action_ref: EntryQualifierStructure = field(
        metadata={
            "name": "ActionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    period: list[HalfOpenTimestampOutputRangeStructure] = field(
        default_factory=list,
        metadata={
            "name": "Period",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    recorded_at_time: XmlDateTime = field(
        metadata={
            "name": "RecordedAtTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    version: SituationVersion | None = field(
        default=None,
        metadata={
            "name": "Version",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    source_ref: ParticipantRefStructure | None = field(
        default=None,
        metadata={
            "name": "SourceRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    owner_ref: OrganisationRefStructure | None = field(
        default=None,
        metadata={
            "name": "OwnerRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    perspective: list[PerspectiveEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "Perspective",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
    action_priority: int | None = field(
        default=None,
        metadata={
            "name": "ActionPriority",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    action_is_closing: bool | None = field(
        default=None,
        metadata={
            "name": "ActionIsClosing",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    textual_content: list[TextualContentStructure] = field(
        default_factory=list,
        metadata={
            "name": "TextualContent",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
