from __future__ import annotations

from dataclasses import dataclass, field

from .positive_integer import PositiveInteger
from .stream_filter_mac_address import StreamFilterMacAddress

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class StreamFilterRuleDataLinkLayer:
    """
    Configuration of filter rules on the DataLink layer.

    :ivar destination_mac_address: Filter to match packets with the
        destination MAC address/mask.
    :ivar ether_type: Filter to match packets based on the EtherType
        field in the Ethernet frame.
    :ivar source_mac_address: Filter to match packets with the source
        MAC address/mask.
    :ivar vlan_id: Filter of packets with a VlanId.

        Note: for double tagged Ethernet frames the filter rule
        primitive will be applied to the C-Tag.
    :ivar vlan_priority: Filter of packets with a Vlan priority.

        Note: for double tagged Ethernet frames the filter rule
        primitive will be applied to the C-Tag.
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
        name = "STREAM-FILTER-RULE-DATA-LINK-LAYER"

    destination_mac_address: StreamFilterMacAddress | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-MAC-ADDRESS",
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
    source_mac_address: StreamFilterMacAddress | None = field(
        default=None,
        metadata={
            "name": "SOURCE-MAC-ADDRESS",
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
