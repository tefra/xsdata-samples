from __future__ import annotations

from dataclasses import dataclass, field

from .mac_address_string import MacAddressString
from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DataLinkLayerRule:
    """
    Configuration of filter rules on the DataLink layer.

    :ivar destination_mac_address: Filter to match packets with the
        destination MAC address.
    :ivar destination_mac_address_mask: Filter to match packets with the
        destination MAC address range. The destinationMacAddress with
        the destinationMacAddressMask defines the MAC address range.
    :ivar ether_type: Filter to match packets based on the EtherType
        field in the Ethernet frame. The EtherType is used to indicate
        which protocol is encapsulated in the payload of the frame.
    :ivar source_mac_address: Filter to match packets with the source
        MAC address.
    :ivar source_mac_address_mask: Filter to match packets with the
        source MAC address range. The sourceMacAddress with the
        sourceMacAddressMask defines the MAC address range.
    :ivar vlan_id: Filter of packets with a specific VlanId.
    :ivar vlan_priority: Filter of packets with a specific Vlan
        priority.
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
        name = "DATA-LINK-LAYER-RULE"

    destination_mac_address: MacAddressString | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-MAC-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    destination_mac_address_mask: MacAddressString | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-MAC-ADDRESS-MASK",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ether_type: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "ETHER-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_mac_address: MacAddressString | None = field(
        default=None,
        metadata={
            "name": "SOURCE-MAC-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_mac_address_mask: MacAddressString | None = field(
        default=None,
        metadata={
            "name": "SOURCE-MAC-ADDRESS-MASK",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    vlan_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "VLAN-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    vlan_priority: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "VLAN-PRIORITY",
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
