from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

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
    :ivar message_contents_or_message_code:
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
    message_contents_or_message_code: (
        DriverMessageStructure.MessageContents | str
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MessageContents",
                    "type": ForwardRef(
                        "DriverMessageStructure.MessageContents"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "MessageCode",
                    "type": str,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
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
        choice: list[
            DriverMessageStructure.DriverScope.EmployeeRef
            | DriverMessageStructure.DriverScope.DutyRef
            | VehicleRef
            | VehicleJourneyRef
            | DirectionRefStructure
            | LineRef
            | AuthorityRefStructure
            | ValidityConditionStructure
            | OperatorRefStructure
            | FramedVehicleJourneyRefStructure
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "EmployeeRef",
                        "type": ForwardRef(
                            "DriverMessageStructure.DriverScope.EmployeeRef"
                        ),
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "DutyRef",
                        "type": ForwardRef(
                            "DriverMessageStructure.DriverScope.DutyRef"
                        ),
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "VehicleRef",
                        "type": VehicleRef,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "VehicleJourneyRef",
                        "type": VehicleJourneyRef,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "DirectionOfLineRef",
                        "type": DirectionRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "LineRef",
                        "type": LineRef,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "TransportAuthorityRef",
                        "type": AuthorityRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "TimeScope",
                        "type": ValidityConditionStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "OperatorRef",
                        "type": OperatorRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "DatedVehicleJourneyRef",
                        "type": FramedVehicleJourneyRefStructure,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
                "min_occurs": 1,
                "max_occurs": 3,
            },
        )

        @dataclass(kw_only=True)
        class EmployeeRef:
            value: str = field()

        @dataclass(kw_only=True)
        class DutyRef:
            value: str = field()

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
