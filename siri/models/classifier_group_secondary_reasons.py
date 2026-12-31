from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.alert_cause import AlertCause
from siri.models.control_action_ref_structure import ControlActionRefStructure
from siri.models.environment_reason import EnvironmentReason
from siri.models.environment_sub_reason import EnvironmentSubReason
from siri.models.equipment_reason import EquipmentReason
from siri.models.equipment_sub_reason import EquipmentSubReason
from siri.models.miscellaneous_reason import MiscellaneousReason
from siri.models.miscellaneous_sub_reason import MiscellaneousSubReason
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.personnel_reason import PersonnelReason
from siri.models.personnel_sub_reason import PersonnelSubReason
from siri.models.public_event_type_enum import PublicEventTypeEnum
from siri.models.undefined_reason import UndefinedReason
from siri.models.unknown_reason import UnknownReason

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ClassifierGroupSecondaryReasons:
    """
    :ivar reason: Reason
    """

    class Meta:
        global_type = False

    reason: list[ClassifierGroupSecondaryReasons.Reason] = field(
        default_factory=list,
        metadata={
            "name": "Reason",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class Reason:
        """
        :ivar choice:
        :ivar choice_1:
        :ivar public_event_reason: Structured classification of Public
            Event, from which a standardized message can be generated.
        :ivar reason_name: Textual classification of nature of
            SITUATION, from which a standardized message can be
            generated. Not normally needed, except when TpegReason and
            PublicEventReason are absent. (Unbounded since SIRI 2.0)
        :ivar control_action_ref: Reference to a ControlAction being a
            reason for the situation. It is place in the ReasonGroup to
            emphasise that the CONTROL ACTION is the reason for the
            SITUATION, and not the way around: in the opposite case (a
            SITUATION being the reason for the CONTROL ACTION, some
            weather condition, or an accident, for example) the CONTROL
            ACTION will refer the SITUATION.

            Note that if the ControlAction is the master ControlAction
            of a GroupOfControlActions it is assumed that the reference
            is valid for all the ControlActions of the group.
        """

        choice: (
            AlertCause
            | UnknownReason
            | MiscellaneousReason
            | PersonnelReason
            | EquipmentReason
            | EnvironmentReason
            | UndefinedReason
        ) = field(
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "AlertCause",
                        "type": AlertCause,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "UnknownReason",
                        "type": UnknownReason,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "MiscellaneousReason",
                        "type": MiscellaneousReason,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "PersonnelReason",
                        "type": PersonnelReason,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "EquipmentReason",
                        "type": EquipmentReason,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "EnvironmentReason",
                        "type": EnvironmentReason,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "UndefinedReason",
                        "type": UndefinedReason,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            }
        )
        choice_1: (
            MiscellaneousSubReason
            | PersonnelSubReason
            | EquipmentSubReason
            | EnvironmentSubReason
            | None
        ) = field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "MiscellaneousSubReason",
                        "type": MiscellaneousSubReason,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "PersonnelSubReason",
                        "type": PersonnelSubReason,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "EquipmentSubReason",
                        "type": EquipmentSubReason,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                    {
                        "name": "EnvironmentSubReason",
                        "type": EnvironmentSubReason,
                        "namespace": "http://www.siri.org.uk/siri",
                    },
                ),
            },
        )
        public_event_reason: PublicEventTypeEnum | None = field(
            default=None,
            metadata={
                "name": "PublicEventReason",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        reason_name: list[NaturalLanguageStringStructure] = field(
            default_factory=list,
            metadata={
                "name": "ReasonName",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        control_action_ref: ControlActionRefStructure | None = field(
            default=None,
            metadata={
                "name": "ControlActionRef",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
