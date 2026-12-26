from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.control_action_ref import ControlActionRef
from siri.models.control_action_ref_structure import ControlActionRefStructure
from siri.models.control_action_structure import ControlActionStructure
from siri.models.driver_message_structure import DriverMessageStructure
from siri.models.extensions_1 import Extensions1
from siri.models.item_ref_structure import ItemRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.situation_ref import SituationRef
from siri.models.vehicle_detecting_structure import VehicleDetectingStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionDeliveryStructure(AbstractServiceDeliveryStructure):
    """
    Type for Delivery for Control Action Service.

    :ivar control_actions: Describes ControlActions
    :ivar groups_of_control_actions: Add one or more ControlActions to a
        set of related ControlActions.
    :ivar revoked_control_actions: Revokes one or several ControlActions
    :ivar driver_messages: Set of message echnaged with dirvers
    :ivar vehicle_detectings: Set of detections of Vehicles
    :ivar note: Text associated with whole delivery. (Unbounded since
        SIRI 2.0)
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    control_actions: ControlActionDeliveryStructure.ControlActions | None = (
        field(
            default=None,
            metadata={
                "name": "controlActions",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    groups_of_control_actions: (
        ControlActionDeliveryStructure.GroupsOfControlActions | None
    ) = field(
        default=None,
        metadata={
            "name": "groupsOfControlActions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    revoked_control_actions: (
        ControlActionDeliveryStructure.RevokedControlActions | None
    ) = field(
        default=None,
        metadata={
            "name": "revokedControlActions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    driver_messages: ControlActionDeliveryStructure.DriverMessages | None = (
        field(
            default=None,
            metadata={
                "name": "driverMessages",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    vehicle_detectings: (
        ControlActionDeliveryStructure.VehicleDetectings | None
    ) = field(
        default=None,
        metadata={
            "name": "vehicleDetectings",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    note: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Note",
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
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class ControlActions:
        control_action: list[ControlActionStructure] = field(
            default_factory=list,
            metadata={
                "name": "ControlAction",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class GroupsOfControlActions:
        """
        :ivar group_of_control_actions: Describes a group of control
            action
        """

        group_of_control_actions: list[
            ControlActionDeliveryStructure.GroupsOfControlActions.GroupOfControlActions
        ] = field(
            default_factory=list,
            metadata={
                "name": "GroupOfControlActions",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

        @dataclass(kw_only=True)
        class GroupOfControlActions:
            """
            :ivar group_of_control_actions_code: Identification of the
                set: can be the Master Case / Situation Id
            :ivar purpose_of_grouping: Functional purpose for which
                GROUPs of CONTROL ACTIONs is defined.
            :ivar description: Contains a generic textual description of
                the Control Action Set (reason for creation the set,
                etc.)
            :ivar master_control_case_ref_or_situation_ref:
            :ivar added_control_actions: Codes of Control Actions added
                to the set (group)
            :ivar removed_control_actions: Codes of Control Actions
                removed from the set (group)
            """

            group_of_control_actions_code: str = field(
                metadata={
                    "name": "GroupOfControlActionsCode",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                }
            )
            purpose_of_grouping: NaturalLanguageStringStructure | None = field(
                default=None,
                metadata={
                    "name": "PurposeOfGrouping",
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
            master_control_case_ref_or_situation_ref: (
                ControlActionRefStructure | SituationRef
            ) = field(
                metadata={
                    "type": "Elements",
                    "choices": (
                        {
                            "name": "MasterControlCaseRef",
                            "type": ControlActionRefStructure,
                            "namespace": "http://www.siri.org.uk/siri",
                        },
                        {
                            "name": "SituationRef",
                            "type": SituationRef,
                            "namespace": "http://www.siri.org.uk/siri",
                        },
                    ),
                }
            )
            added_control_actions: (
                ControlActionDeliveryStructure.GroupsOfControlActions.GroupOfControlActions.AddedControlActions
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "AddedControlActions",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )
            removed_control_actions: (
                ControlActionDeliveryStructure.GroupsOfControlActions.GroupOfControlActions.RemovedControlActions
                | None
            ) = field(
                default=None,
                metadata={
                    "name": "RemovedControlActions",
                    "type": "Element",
                    "namespace": "http://www.siri.org.uk/siri",
                },
            )

            @dataclass(kw_only=True)
            class AddedControlActions:
                """
                :ivar added_control_action_ref: Control Action Code
                """

                added_control_action_ref: list[ControlActionRefStructure] = (
                    field(
                        default_factory=list,
                        metadata={
                            "name": "AddedControlActionRef",
                            "type": "Element",
                            "namespace": "http://www.siri.org.uk/siri",
                            "min_occurs": 1,
                        },
                    )
                )

            @dataclass(kw_only=True)
            class RemovedControlActions:
                """
                :ivar removed_control_action_ref: Control Action Code
                """

                removed_control_action_ref: list[ControlActionRefStructure] = (
                    field(
                        default_factory=list,
                        metadata={
                            "name": "RemovedControlActionRef",
                            "type": "Element",
                            "namespace": "http://www.siri.org.uk/siri",
                            "min_occurs": 1,
                        },
                    )
                )

    @dataclass(kw_only=True)
    class RevokedControlActions:
        """
        :ivar revoked_control_action: Only certain Control Actions can
            be revoked. Revoking will typically only shorten the time
            scope of a Control Action.
        """

        revoked_control_action: list[
            ControlActionDeliveryStructure.RevokedControlActions.RevokedControlAction
        ] = field(
            default_factory=list,
            metadata={
                "name": "RevokedControlAction",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

        @dataclass(kw_only=True)
        class RevokedControlAction:
            """
            :ivar control_action_ref_or_item_identifier_ref:
            :ivar revoked_from_date_time: Time at which the
                ControlAction has been revoke, or will be revoked.
            :ivar source_note: This is a note including a hint of who
                revoked this control action. It could include name and
                organisational unit of the information provider
            """

            control_action_ref_or_item_identifier_ref: (
                ControlActionRef | ItemRefStructure
            ) = field(
                metadata={
                    "type": "Elements",
                    "choices": (
                        {
                            "name": "ControlActionRef",
                            "type": ControlActionRef,
                            "namespace": "http://www.siri.org.uk/siri",
                        },
                        {
                            "name": "ItemIdentifierRef",
                            "type": ItemRefStructure,
                            "namespace": "http://www.siri.org.uk/siri",
                        },
                    ),
                }
            )
            revoked_from_date_time: XmlDateTime | None = field(
                default=None,
                metadata={
                    "name": "RevokedFromDateTime",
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

    @dataclass(kw_only=True)
    class DriverMessages:
        """
        :ivar driver_message: Describes a message exchanges with a
            driver
        """

        driver_message: list[DriverMessageStructure] = field(
            default_factory=list,
            metadata={
                "name": "DriverMessage",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class VehicleDetectings:
        """
        :ivar vehicle_detecting: Describes a vehicle detection
        """

        vehicle_detecting: list[VehicleDetectingStructure] = field(
            default_factory=list,
            metadata={
                "name": "VehicleDetecting",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "min_occurs": 1,
            },
        )
