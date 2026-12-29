from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .boolean import Boolean
from .can_cluster_bus_off_recovery import CanClusterBusOffRecovery
from .can_physical_channel import CanPhysicalChannel
from .ethernet_physical_channel import EthernetPhysicalChannel
from .flexray_physical_channel import FlexrayPhysicalChannel
from .integer import Integer
from .j_1939_bus_type_enum import J1939BusTypeEnum
from .lin_physical_channel import LinPhysicalChannel
from .positive_integer import PositiveInteger
from .positive_unlimited_integer import PositiveUnlimitedInteger
from .string import String
from .time_value import TimeValue
from .ttcan_physical_channel import TtcanPhysicalChannel
from .user_defined_physical_channel import UserDefinedPhysicalChannel

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class J1939ClusterConditional:
    """
    This element was generated/modified due to an atpVariation stereotype.

    :ivar baudrate: Channels speed in bits/s.
    :ivar com_m_light_timeout: Defines the timeout (in seconds) after
        COMM_FULL_COMMUNICATION sub-state COMM_FULL_COM_READY_SLEEP is
        left in the ComM channel state machine.
    :ivar physical_channels: This relationship defines which channel
        element belongs to which cluster. A channel shall be assigned to
        exactly one cluster, whereas a cluster may have one or more
        channels.
    :ivar protocol_name: The name of the protocol used.
    :ivar protocol_version: The version of the protocol used.
    :ivar speed: This attribute is deprecated and is replaced by the
        attribute "baudrate".

        Old description: Channels speed in kbps.
    :ivar bus_off_recovery: CAN bus off monitoring / recovery at system
        level.
    :ivar can_fd_baudrate: Specifies the data segment baud rate of the
        controller in bits/s.
    :ivar can_xl_baudrate: Specifies the data segment baud rate of the
        CAN XL controller in bits/s.
    :ivar dcm_bus_type: Identification of a network to which the
        broadcast of messages is started by the DM13 command message.
    :ivar network_id: This represents the network ID for the J1939
        cluster.
    :ivar request_2_support: Enables support for the Request2 PGN
        (RQST2).
    :ivar uses_address_arbitration: Defines whether the nodes attached
        to this channel use an initial address claim, and whether they
        react to contending address claims of other nodes.

        True: The initial address claim is sent, and the node reacts to
        address claims of other nodes.

        False: The node only sends an address claim upon request, and
        does not care for contending address claims.
    :ivar uses_multi_pg: This attribute shall only be configured for a
        CanCluster that supports CAN FD. If configured and set to False,
        the J1939 communication on this cluster is expected to adhere to
        J1939-21. Otherwise, the J1939 communication is expected to
        adhere to J1939-22. Note: The communication of the J1939
        specific modules is derived taking this setting into account.
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype.
    :ivar s: Checksum calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine if
        an ArObject has changed. The checksum has no semantic meaning
        for an AUTOSAR model and there is no requirement for AUTOSAR
        tools to manage the checksum.
    :ivar t: Timestamp calculated by the user's tool environment for an
        ArObject. May be used in an own tool environment to determine
        the last change of an ArObject. The timestamp has no semantic
        meaning for an AUTOSAR model and there is no requirement for
        AUTOSAR tools to manage the timestamp.
    """

    class Meta:
        name = "J-1939-CLUSTER-CONDITIONAL"

    baudrate: PositiveUnlimitedInteger | None = field(
        default=None,
        metadata={
            "name": "BAUDRATE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    com_m_light_timeout: TimeValue | None = field(
        default=None,
        metadata={
            "name": "COM-M-LIGHT-TIMEOUT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    physical_channels: J1939ClusterConditional.PhysicalChannels | None = field(
        default=None,
        metadata={
            "name": "PHYSICAL-CHANNELS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    protocol_name: String | None = field(
        default=None,
        metadata={
            "name": "PROTOCOL-NAME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    protocol_version: String | None = field(
        default=None,
        metadata={
            "name": "PROTOCOL-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    speed: Integer | None = field(
        default=None,
        metadata={
            "name": "SPEED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    bus_off_recovery: CanClusterBusOffRecovery | None = field(
        default=None,
        metadata={
            "name": "BUS-OFF-RECOVERY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    can_fd_baudrate: PositiveUnlimitedInteger | None = field(
        default=None,
        metadata={
            "name": "CAN-FD-BAUDRATE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    can_xl_baudrate: PositiveUnlimitedInteger | None = field(
        default=None,
        metadata={
            "name": "CAN-XL-BAUDRATE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dcm_bus_type: J1939BusTypeEnum | None = field(
        default=None,
        metadata={
            "name": "DCM-BUS-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    network_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "NETWORK-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    request_2_support: Boolean | None = field(
        default=None,
        metadata={
            "name": "REQUEST-2-SUPPORT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    uses_address_arbitration: Boolean | None = field(
        default=None,
        metadata={
            "name": "USES-ADDRESS-ARBITRATION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    uses_multi_pg: Boolean | None = field(
        default=None,
        metadata={
            "name": "USES-MULTI-PG",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    variation_point: VariationPoint | None = field(
        default=None,
        metadata={
            "name": "VARIATION-POINT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    s: str | None = field(
        default=None,
        metadata={
            "name": "S",
            "type": "Attribute",
        },
    )
    t: str | None = field(
        default=None,
        metadata={
            "name": "T",
            "type": "Attribute",
            "pattern": r"^(?:([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?)$",
        },
    )

    @dataclass(kw_only=True)
    class PhysicalChannels:
        choice: list[
            CanPhysicalChannel
            | EthernetPhysicalChannel
            | FlexrayPhysicalChannel
            | LinPhysicalChannel
            | TtcanPhysicalChannel
            | UserDefinedPhysicalChannel
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "CAN-PHYSICAL-CHANNEL",
                        "type": CanPhysicalChannel,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "ETHERNET-PHYSICAL-CHANNEL",
                        "type": EthernetPhysicalChannel,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "FLEXRAY-PHYSICAL-CHANNEL",
                        "type": FlexrayPhysicalChannel,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "LIN-PHYSICAL-CHANNEL",
                        "type": LinPhysicalChannel,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "TTCAN-PHYSICAL-CHANNEL",
                        "type": TtcanPhysicalChannel,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "USER-DEFINED-PHYSICAL-CHANNEL",
                        "type": UserDefinedPhysicalChannel,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )
