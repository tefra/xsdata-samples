from __future__ import annotations

from dataclasses import dataclass, field

from .do_ip_interface import DoIpInterface
from .do_ip_logic_address import DoIpLogicAddress
from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DoIpConfig:
    """
    This element defines the DoIp configuration for a specific Ecu.

    :ivar do_ip_protocol_version: Configures the DoIP protocol version
        used in the generic DoIP header. The valid range of this
        parameter is defined by the always latest release of ISO 13400-2
        and can be extended with every new release of the ISO document.
        As example a value of 0x03 defines the ISO 13400-2:2019 release.
    :ivar doip_interfaces: DoIP node consists of one or several
        DoIPInterfaces over which the ECU is able to communicate via
        DoIP independently. I.e. DoIP functionalities on each IP
        interface are isolated from each other.
    :ivar logic_address: Describes the logical address of the DoIP
        entity,  i.e. the Local Address that will route diagnostic
        requests to the Dcm of the DoIP entity.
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
        name = "DO-IP-CONFIG"

    do_ip_protocol_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "DO-IP-PROTOCOL-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    doip_interfaces: DoIpConfig.DoipInterfaces | None = field(
        default=None,
        metadata={
            "name": "DOIP-INTERFACES",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    logic_address: DoIpLogicAddress | None = field(
        default=None,
        metadata={
            "name": "LOGIC-ADDRESS",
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
    class DoipInterfaces:
        do_ip_interface: list[DoIpInterface] = field(
            default_factory=list,
            metadata={
                "name": "DO-IP-INTERFACE",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
