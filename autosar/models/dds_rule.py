from __future__ import annotations

from dataclasses import dataclass, field

from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DdsRule:
    """
    Configuration of a DDS firewall rule.

    :ivar app_id: Filter for DDSI-RTPS messages in which the appId in
        the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches.
    :ivar host_id: Filter for DDSI-RTPS messages in which the hostId in
        the DDSI-RTPS header and the INFO_DST (0x0E) submessage matches.
    :ivar instance_id: Filter for DDSI-RTPS messages in which the
        instanceId in the DDSI-RTPS header and the INFO_DST (0x0E)
        submessage matches.
    :ivar major_protocol_version: Filter for DDSI-RTPS messages in which
        the majorProtocolVersion in the DDSI-RTPS header matches.
    :ivar minor_protocol_version: Filter for DDSI-RTPS messages in which
        the minorProtocolVersion in the DDSI-RTPS header matches.
    :ivar product_id: Filter for DDSI-RTPS messages in which the
        productId in the DDSI-RTPS header matches.
    :ivar reader_entity_id: Filter for DDSI-RTPS messages in which the
        readerEntityID in a DDSI-RTPS submessage matches
    :ivar submessage_type: Defines the allowed submessage type in the
        DDSI-RTPS message
    :ivar vendor_id: Filter for DDSI-RTPS messages in which the vendorId
        in the DDSI-RTPS header matches.
    :ivar writer_entity_id: Filter for DDSI-RTPS messages in which the
        writerEntityID in a DDSI-RTPS submessage matches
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
        name = "DDS-RULE"

    app_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "APP-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    host_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "HOST-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    instance_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "INSTANCE-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    major_protocol_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAJOR-PROTOCOL-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    minor_protocol_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MINOR-PROTOCOL-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    product_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PRODUCT-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    reader_entity_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "READER-ENTITY-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    submessage_type: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SUBMESSAGE-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    vendor_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "VENDOR-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    writer_entity_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "WRITER-ENTITY-ID",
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
