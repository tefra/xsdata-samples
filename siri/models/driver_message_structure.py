from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_identified_item_structure import (
    AbstractIdentifiedItemStructure,
)
from siri.models.authority_ref_structure import AuthorityRefStructure
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.entry_qualifier_structure import EntryQualifierStructure
from siri.models.extensions_1 import Extensions1
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.line_ref import LineRef
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.situation_ref import SituationRef
from siri.models.validity_condition_structure import ValidityConditionStructure
from siri.models.vehicle_journey_ref import VehicleJourneyRef
from siri.models.vehicle_ref import VehicleRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DriverMessageStructure(AbstractIdentifiedItemStructure):
    """
    Type for individual Message exchanged with driver.

    :ivar message_identifier: Identifier of MESSAGE within a
        Participant.
    :ivar message_version: Optional version number of update to previous
        message.
    :ivar valid_until_time: Time until when message is valid. If absent
        unopen ended.
    :ivar situation_ref:
    :ivar message_heading: Title of the message.
    :ivar message_contents: Messages, possibly multiple if multiple
        languages are to be used
    :ivar message_code: Code corresponding to the message: the code can
        be used to replace the message content; it has to be agreed
        between participant ahead of the exchange
    :ivar originated_by_driver: if TRUE means that the message was
        originated by the driver (default FALSE, meaning that the
        Message is sent to the driver)
    :ivar call_for_means: if TRUE means that it is a message sent to a
        PARKING POINT to ask for the disposal of resources in stand-by.
    :ivar call_for_repairs: if TRUE means that it is a message sent to a
        sent to a GARAGE to ask for repair of a VEHICLE.
    :ivar driver_scope: Identification of the DRIVER
    :ivar extensions:
    :ivar format_ref: Reference to a format of the Content. If absent,
        free text.
    """

    message_identifier: EntryQualifierStructure = field(
        metadata={
            "name": "MessageIdentifier",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    message_version: int | None = field(
        default=None,
        metadata={
            "name": "MessageVersion",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    valid_until_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ValidUntilTime",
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
    message_heading: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "MessageHeading",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    message_contents: DriverMessageStructure.MessageContents | None = field(
        default=None,
        metadata={
            "name": "MessageContents",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    message_code: str | None = field(
        default=None,
        metadata={
            "name": "MessageCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    originated_by_driver: bool | None = field(
        default=None,
        metadata={
            "name": "OriginatedByDriver",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    call_for_means: bool | None = field(
        default=None,
        metadata={
            "name": "CallForMeans",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    call_for_repairs: bool | None = field(
        default=None,
        metadata={
            "name": "CallForRepairs",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    driver_scope: DriverMessageStructure.DriverScope = field(
        metadata={
            "name": "DriverScope",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    format_ref: str | None = field(
        default=None,
        metadata={
            "name": "formatRef",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class DriverScope:
        """
        :ivar employee_ref: Reference to the concerned employee (most
            probably the driver)
        :ivar duty_ref: Reference to the concerned duty (work to be
            performed by a driver on a particular day)
        :ivar vehicle_ref:
        :ivar vehicle_journey_ref:
        :ivar direction_of_line_ref: Reference to the direction of the
            VEHICLE JOURNEY
        :ivar line_ref:
        :ivar transport_authority_ref: AUTHORITY to which the VEHICLE
            JOURNEY belongs
        :ivar time_scope: Time scope of the DATED VEHICLE JOURNEY
        :ivar operator_ref: Reference to the OPERATOR of the DATED
            VEHICLE JOURNEY to cancel
        :ivar dated_vehicle_journey_ref: Identification of the DATED
            VEHICLE JOURNEY to cancel
        """

        employee_ref: str | None = field(
            default=None,
            metadata={
                "name": "EmployeeRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        duty_ref: str | None = field(
            default=None,
            metadata={
                "name": "DutyRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        vehicle_ref: VehicleRef | None = field(
            default=None,
            metadata={
                "name": "VehicleRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        vehicle_journey_ref: VehicleJourneyRef | None = field(
            default=None,
            metadata={
                "name": "VehicleJourneyRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        direction_of_line_ref: DirectionRefStructure | None = field(
            default=None,
            metadata={
                "name": "DirectionOfLineRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        line_ref: LineRef | None = field(
            default=None,
            metadata={
                "name": "LineRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        transport_authority_ref: AuthorityRefStructure | None = field(
            default=None,
            metadata={
                "name": "TransportAuthorityRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        time_scope: ValidityConditionStructure | None = field(
            default=None,
            metadata={
                "name": "TimeScope",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        operator_ref: OperatorRefStructure | None = field(
            default=None,
            metadata={
                "name": "OperatorRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        dated_vehicle_journey_ref: FramedVehicleJourneyRefStructure | None = (
            field(
                default=None,
                metadata={
                    "name": "DatedVehicleJourneyRef",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
        )

    @dataclass(kw_only=True)
    class MessageContents:
        """
        :ivar message_content: Contains additional information, specific
            for the driver, that can not be expressed in data.
            Multiplicity for multiple languages.
        """

        message_content: list[NaturalLanguageStringStructure] = field(
            default_factory=list,
            metadata={
                "name": "MessageContent",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
