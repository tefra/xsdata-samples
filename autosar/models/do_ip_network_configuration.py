from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .do_ip_eid_retrieval_enum import DoIpEidRetrievalEnum
from .do_ip_network_configuration_design_subtypes_enum import (
    DoIpNetworkConfigurationDesignSubtypesEnum,
)
from .platform_module_ethernet_endpoint_configuration_subtypes_enum import (
    PlatformModuleEthernetEndpointConfigurationSubtypesEnum,
)
from .positive_integer import PositiveInteger
from .ref import Ref
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DoIpNetworkConfiguration:
    """
    This element collects DoIP properties that are network interface
    specific.

    :ivar eid_retrieval: This attribute defines how DoIp Entitiy
        Identification is retrieved.
    :ivar is_activation_line_dependent: This attribute defines whether
        the network interface

        * is started "on-demand" when an activation line is sensed or
        * is always available.
    :ivar max_initial_vehicle_announcement_time: Upper bound for the
        time to wait in [s] for sending first vehicle announcement
        message after IP address assignment. Represents parameter
        A_DoIP_Announce_Wait of ISO 13400-2:2019. The value of this
        timing shall be determined randomly in the closed interval
        [0..maxInitialVehicleAnnouncementTime].
    :ivar max_tester_connections: Maximum amount of tester connections
        that shall be maintained at one time before alive check is
        performed.
    :ivar network_configuration_design_ref: Reference to the DoIP
        network configuration design that this DoIpNetworkConfiguration
        implements.
    :ivar network_configuration_refs: Network configuration (Protocol,
        Port, IP Address) for transmission of DoIP messages on a
        specific VLAN.
    :ivar network_interface_id: This attribute defines the identifier
        for the DoIPInterface.
    :ivar tcp_alive_check_response_timeout: Timeout in [s] for waiting
        for a response to an Alive Check request before the connection
        is considered to be disconnected. Represents parameter
        T_TCP_AliveCheck of ISO 13400-2:2019.
    :ivar tcp_general_inactivity_time: Timeout in [s] for maximum
        inactivity of a TCP socket connection before the DoIP module
        will close the according socket connection. Represents parameter
        T_TCP_General_Inactivity of ISO 13400-2:2019.
    :ivar tcp_initial_inactivity_time: Timeout in [s] used for initial
        inactivity of a connected TCP socket connection directly after
        socket connection. Represents parameter T_TCP_Initial_Inactivity
        of ISO 13400-2:2019.
    :ivar vehicle_announcement_count: Number of vehicle announcement
        messages on IP address assignment. Represents parameter
        A_DoIP_Announce_Num of ISO 13400-2:2019.
    :ivar vehicle_announcement_interval: Time to wait in [s] for sending
        subsequent vehicle announcement messages. Represents parameter
        A_DoIP_Announce_Interval of ISO 13400-2:2019.
    :ivar vehicle_identification_sync_status: Defines if the optional
        VIN/GID synchronization status is used additionally in the
        vehicle identification/announcement.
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
        name = "DO-IP-NETWORK-CONFIGURATION"

    eid_retrieval: DoIpEidRetrievalEnum | None = field(
        default=None,
        metadata={
            "name": "EID-RETRIEVAL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    is_activation_line_dependent: Boolean | None = field(
        default=None,
        metadata={
            "name": "IS-ACTIVATION-LINE-DEPENDENT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_initial_vehicle_announcement_time: TimeValue | None = field(
        default=None,
        metadata={
            "name": "MAX-INITIAL-VEHICLE-ANNOUNCEMENT-TIME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_tester_connections: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-TESTER-CONNECTIONS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    network_configuration_design_ref: (
        DoIpNetworkConfiguration.NetworkConfigurationDesignRef | None
    ) = field(
        default=None,
        metadata={
            "name": "NETWORK-CONFIGURATION-DESIGN-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    network_configuration_refs: (
        DoIpNetworkConfiguration.NetworkConfigurationRefs | None
    ) = field(
        default=None,
        metadata={
            "name": "NETWORK-CONFIGURATION-REFS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    network_interface_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "NETWORK-INTERFACE-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tcp_alive_check_response_timeout: TimeValue | None = field(
        default=None,
        metadata={
            "name": "TCP-ALIVE-CHECK-RESPONSE-TIMEOUT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tcp_general_inactivity_time: TimeValue | None = field(
        default=None,
        metadata={
            "name": "TCP-GENERAL-INACTIVITY-TIME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    tcp_initial_inactivity_time: TimeValue | None = field(
        default=None,
        metadata={
            "name": "TCP-INITIAL-INACTIVITY-TIME",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    vehicle_announcement_count: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "VEHICLE-ANNOUNCEMENT-COUNT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    vehicle_announcement_interval: TimeValue | None = field(
        default=None,
        metadata={
            "name": "VEHICLE-ANNOUNCEMENT-INTERVAL",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    vehicle_identification_sync_status: Boolean | None = field(
        default=None,
        metadata={
            "name": "VEHICLE-IDENTIFICATION-SYNC-STATUS",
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
    class NetworkConfigurationDesignRef(Ref):
        dest: DoIpNetworkConfigurationDesignSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class NetworkConfigurationRefs:
        network_configuration_ref: list[
            DoIpNetworkConfiguration.NetworkConfigurationRefs.NetworkConfigurationRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "NETWORK-CONFIGURATION-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class NetworkConfigurationRef(Ref):
            dest: PlatformModuleEthernetEndpointConfigurationSubtypesEnum = (
                field(
                    metadata={
                        "name": "DEST",
                        "type": "Attribute",
                    }
                )
            )
