from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.control_action_payload_group_control_actions import (
    ControlActionPayloadGroupControlActions,
)
from siri.models.control_action_payload_group_driver_messages import (
    ControlActionPayloadGroupDriverMessages,
)
from siri.models.control_action_payload_group_groups_of_control_actions import (
    ControlActionPayloadGroupGroupsOfControlActions,
)
from siri.models.control_action_payload_group_revoked_control_actions import (
    ControlActionPayloadGroupRevokedControlActions,
)
from siri.models.control_action_payload_group_vehicle_detectings import (
    ControlActionPayloadGroupVehicleDetectings,
)
from siri.models.extensions_1 import Extensions1
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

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

    control_actions: ControlActionPayloadGroupControlActions | None = field(
        default=None,
        metadata={
            "name": "controlActions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    groups_of_control_actions: (
        ControlActionPayloadGroupGroupsOfControlActions | None
    ) = field(
        default=None,
        metadata={
            "name": "groupsOfControlActions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    revoked_control_actions: (
        ControlActionPayloadGroupRevokedControlActions | None
    ) = field(
        default=None,
        metadata={
            "name": "revokedControlActions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    driver_messages: ControlActionPayloadGroupDriverMessages | None = field(
        default=None,
        metadata={
            "name": "driverMessages",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_detectings: ControlActionPayloadGroupVehicleDetectings | None = (
        field(
            default=None,
            metadata={
                "name": "vehicleDetectings",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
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
