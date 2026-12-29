from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .can_physical_channel import CanPhysicalChannel
from .coupling_port_connection import CouplingPortConnection
from .ethernet_physical_channel import EthernetPhysicalChannel
from .flexray_physical_channel import FlexrayPhysicalChannel
from .integer import Integer
from .lin_physical_channel import LinPhysicalChannel
from .mac_multicast_group import MacMulticastGroup
from .positive_unlimited_integer import PositiveUnlimitedInteger
from .string import String
from .time_value import TimeValue
from .ttcan_physical_channel import TtcanPhysicalChannel
from .user_defined_physical_channel import UserDefinedPhysicalChannel

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class EthernetClusterConditional:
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
    :ivar coupling_port_connections: Specification of connections
        between CouplingElements and EcuInstances.
    :ivar coupling_port_startup_active_time: The attribute specifies the
        time in second a coupling port is switched on to enable the host
        ECU (ECU that maintains an Ethernet switch) to listen to the
        network for potential network management requests.
    :ivar coupling_port_switchoff_delay: Switch off delay for
        CouplingPorts in seconds. It denotes the delay of switching off
        couplingPorts after the request to switch off a couplingPort was
        issued. (e.g. switch off of Ethernet switch ports).
    :ivar mac_multicast_groups: MacMulticastGroup that is defined for
        the Subnet (EthernetCluster).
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
        name = "ETHERNET-CLUSTER-CONDITIONAL"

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
    physical_channels: EthernetClusterConditional.PhysicalChannels | None = (
        field(
            default=None,
            metadata={
                "name": "PHYSICAL-CHANNELS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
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
    coupling_port_connections: (
        EthernetClusterConditional.CouplingPortConnections | None
    ) = field(
        default=None,
        metadata={
            "name": "COUPLING-PORT-CONNECTIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    coupling_port_startup_active_time: TimeValue | None = field(
        default=None,
        metadata={
            "name": "COUPLING-PORT-STARTUP-ACTIVE-TIME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    coupling_port_switchoff_delay: TimeValue | None = field(
        default=None,
        metadata={
            "name": "COUPLING-PORT-SWITCHOFF-DELAY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    mac_multicast_groups: (
        EthernetClusterConditional.MacMulticastGroups | None
    ) = field(
        default=None,
        metadata={
            "name": "MAC-MULTICAST-GROUPS",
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

    @dataclass(kw_only=True)
    class CouplingPortConnections:
        coupling_port_connection: list[CouplingPortConnection] = field(
            default_factory=list,
            metadata={
                "name": "COUPLING-PORT-CONNECTION",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class MacMulticastGroups:
        mac_multicast_group: list[MacMulticastGroup] = field(
            default_factory=list,
            metadata={
                "name": "MAC-MULTICAST-GROUP",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
