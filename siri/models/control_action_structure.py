from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_control_action_header_structure import (
    AbstractControlActionHeaderStructure,
)
from siri.models.call_cancellation_action_structure import (
    CallCancellationActionStructure,
)
from siri.models.cancelled_connection import CancelledConnection
from siri.models.change_of_journey_timing import ChangeOfJourneyTiming
from siri.models.change_of_stop_point_status import ChangeOfStopPointStatus
from siri.models.control_action_reason import ControlActionReason
from siri.models.defaulted_text_structure import DefaultedTextStructure
from siri.models.extensions_1 import Extensions1
from siri.models.extra_connection import ExtraConnection
from siri.models.flexible_journey_activation import FlexibleJourneyActivation
from siri.models.image_structure import ImageStructure
from siri.models.info_link_structure_2 import InfoLinkStructure2
from siri.models.journey_cancellation import JourneyCancellation
from siri.models.journey_creation import JourneyCreation
from siri.models.journey_pattern_modification import JourneyPatternModification
from siri.models.modified_connection import ModifiedConnection
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.situation_ref import SituationRef
from siri.models.vehicle_work_assignment import VehicleWorkAssignment

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionStructure(AbstractControlActionHeaderStructure):
    """
    Type for individual CONTROL ACTION.

    :ivar reason: Reason for which the ControlAction is performed
    :ivar registration_date_time: This is the official time used for
        penalty-decisions. It could be the time a fax or phone call
        laying the basis for a control action reached the transport
        authority.
    :ivar source_note: This is a note including a hint of who originally
        supplied a manual report leading to this control action. It
        could include name and organisational unit of the information
        provider.
    :ivar description: Contains a generic textual description of the
        CONTROL ACTION and additional information that can not be
        expressed in data (for CONTROL CENTER and PASSENGER information)
    :ivar message_to_driver: Contains additional information, specific
        for the driver, that can not be expressed in data.
    :ivar journey_creation: CONTROL ACTION consisting in adding a
        completely new DATED VEHICLE JOURNEY
    :ivar journey_cancellation: CONTROL ACTION consisting in deleting a
        DATED VEHICLE JOURNEY from the latest valid plan.
    :ivar partial_journey_cancellation: CONTROL ACTION consisting in
        assigning a JOURNEY PATTERN that is a subset of the original
        JOURNEY PATTERN to a DATED VEHICLE JOURNEY; thus specifically
        expressing that a part of a DATED VEHICLE JOURNEY has been
        cancelled. Can be used for shortened journeys and when stops are
        bypassed by certain journeys
    :ivar flexible_journey_activation: CONTROL ACTION consisting in
        activating a DATED VEHICLE JOURNEY that has an activation (i.e.
        booking) pre-condition.
    :ivar change_of_journey_pattern: A CONTROL ACTION consisting in
        assigning a new JOURNEY PATTERN (and possibly the ROUTE
        supporting it) to a DATED VEHICLE JOURNEY. Can be used when
        stops are replaced by other stops on certain journeys
    :ivar change_of_journey_timing: Simplified view mixing Transmodel,’s
        RESPACING, RESORPTION, DEPARTURE LAG and DEPARTURE EXCHANGE (all
        resulting in some changes in the passing times)
    :ivar change_of_stop_point_status: This report can be used when a
        stop is closed for all journeys.
    :ivar interchange_creation: CONTROL ACTION consisting in adding a
        completely new DATED VEHICLE JOURNEY INTERCHANGE between a
        feeder DATED VEHICLE JOURNEY and a distributor DATED VEHICLE
        JOURNEY
    :ivar interchange_cancellation: CONTROL ACTION consisting in
        deleting a DATED VEHICLE JOURNEY INTERCHANGE from the latest
        valid plan so that a distributor DATED VEHICLE JOURNEY no longer
        needs to wait for a feeder DATED VEHICLE JOURNEY.
    :ivar interchange_modification: CONTROL ACTION expressing that the
        duration a distributor DATED VEHICLE JOURNEY needs to wait for a
        feeder DATED VEHICLE JOURNEY in a DATED VEHICLE JOURNEY
        INTERCHANGE is changed or that a different DATED VEHICLE JOURNEY
        is to wait for the feeder.
    :ivar vehicle_work_assignment: The assignment, or the cancellation
        of an assignment, of a LOGICAL VEHICLE to a planned work,
        represented as DATED BLOCKs or as DATED VEHICLE JOURNEYs. This
        assignment may be overridden by a further assignment.
    :ivar situation_ref:
    :ivar situation_description:
    :ivar needs_associated_passenger_information: Whether some passenger
        information shall be associated to this CONTROL ACTION (meaning
        that if no SituationRef is associated, then some information
        shall be created)
    :ivar extensions:
    """

    reason: ControlActionReason | None = field(
        default=None,
        metadata={
            "name": "Reason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    registration_date_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "RegistrationDateTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    source_note: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "SourceNote",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    description: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    message_to_driver: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "MessageToDriver",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    journey_creation: JourneyCreation | None = field(
        default=None,
        metadata={
            "name": "JourneyCreation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    journey_cancellation: JourneyCancellation | None = field(
        default=None,
        metadata={
            "name": "JourneyCancellation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    partial_journey_cancellation: CallCancellationActionStructure | None = (
        field(
            default=None,
            metadata={
                "name": "PartialJourneyCancellation",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    flexible_journey_activation: FlexibleJourneyActivation | None = field(
        default=None,
        metadata={
            "name": "FlexibleJourneyActivation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    change_of_journey_pattern: JourneyPatternModification | None = field(
        default=None,
        metadata={
            "name": "ChangeOfJourneyPattern",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    change_of_journey_timing: ChangeOfJourneyTiming | None = field(
        default=None,
        metadata={
            "name": "ChangeOfJourneyTiming",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    change_of_stop_point_status: ChangeOfStopPointStatus | None = field(
        default=None,
        metadata={
            "name": "ChangeOfStopPointStatus",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    interchange_creation: ExtraConnection | None = field(
        default=None,
        metadata={
            "name": "InterchangeCreation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    interchange_cancellation: CancelledConnection | None = field(
        default=None,
        metadata={
            "name": "InterchangeCancellation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    interchange_modification: ModifiedConnection | None = field(
        default=None,
        metadata={
            "name": "InterchangeModification",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_work_assignment: VehicleWorkAssignment | None = field(
        default=None,
        metadata={
            "name": "VehicleWorkAssignment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_ref: SituationRef | None = field(
        default=None,
        metadata={
            "name": "SituationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_description: (
        ControlActionStructure.SituationDescription | None
    ) = field(
        default=None,
        metadata={
            "name": "SituationDescription",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    needs_associated_passenger_information: bool | None = field(
        default=None,
        metadata={
            "name": "NeedsAssociatedPassengerInformation",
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

    @dataclass(kw_only=True)
    class SituationDescription:
        """
        :ivar language: Default language.
        :ivar summary: Summary of SITUATION. If absent should be
            generated from structure elements, and/or by condensing
            Description. (Unbounded since SIRI 2.0)
        :ivar description: Description of SITUATION. Should not repeat
            any strap line included in Summary. (Unbounded since SIRI
            2.0)
        :ivar detail: Additional descriptive details about the SITUATION
            (Unbounded since SIRI 2.0).
        :ivar advice: Further advice to passengers. (Unbounded since
            SIRI 2.0)
        :ivar internal: For internal information only, not passenger
            relevant
        :ivar images: Any images associated with SITUATION.
        :ivar info_links: Hyperlinks to other resources associated with
            SITUATION.
        """

        language: str | None = field(
            default=None,
            metadata={
                "name": "Language",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "en",
            },
        )
        summary: list[DefaultedTextStructure] = field(
            default_factory=list,
            metadata={
                "name": "Summary",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        description: list[DefaultedTextStructure] = field(
            default_factory=list,
            metadata={
                "name": "Description",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        detail: list[DefaultedTextStructure] = field(
            default_factory=list,
            metadata={
                "name": "Detail",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        advice: list[DefaultedTextStructure] = field(
            default_factory=list,
            metadata={
                "name": "Advice",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        internal: DefaultedTextStructure | None = field(
            default=None,
            metadata={
                "name": "Internal",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        images: ControlActionStructure.SituationDescription.Images | None = (
            field(
                default=None,
                metadata={
                    "name": "Images",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
        )
        info_links: (
            ControlActionStructure.SituationDescription.InfoLinks | None
        ) = field(
            default=None,
            metadata={
                "name": "InfoLinks",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )

        @dataclass(kw_only=True)
        class Images:
            """
            :ivar image: Image description.
            """

            image: list[ImageStructure] = field(
                default_factory=list,
                metadata={
                    "name": "Image",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                    "min_occurs": 1,
                },
            )

        @dataclass(kw_only=True)
        class InfoLinks:
            """
            :ivar info_link: Hyperlink description.
            """

            info_link: list[InfoLinkStructure2] = field(
                default_factory=list,
                metadata={
                    "name": "InfoLink",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                    "min_occurs": 1,
                },
            )
