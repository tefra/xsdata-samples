from __future__ import annotations

from dataclasses import dataclass, field

from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class SomeipSdRule:
    """
    Configuration of SOME/IP Service Discovery firewall rules.

    :ivar entry_type: Filter for SOME/IP SD messages in which the
        entryType in the SOME/IP header matches.
    :ivar event_group_id: Filter for SOME/IP SD messages in which the
        eventGroupId in the SOME/IP header matches.
    :ivar max_major_version: Filter for SOME/IP SD messages in which the
        MajorVersion in the SOME/IP header is smaller or equal than
        maxMajorVersion.
    :ivar max_minor_version: Filter for SOME/IP SD messages in which the
        MinorVersion in the SOME/IP header is smaller or equal than
        maxMinorVersion.
    :ivar min_major_version: Filter for SOME/IP SD messages in which the
        MajorVersion in the SOME/IP header is greater or equal than
        minMajorVersion.
    :ivar min_minor_version: Filter for SOME/IP SD messages in which the
        MinorVersion in the SOME/IP header is greater or equal than
        minMinorVersion.
    :ivar service_instance_id: Filter for SOME/IP SD messages in which
        the serviceInstanceId in the SOME/IP header matches.
    :ivar service_interface_id: Filter for SOME/IP SD messages in which
        the serviceInterfaceId in the SOME/IP header matches.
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
        name = "SOMEIP-SD-RULE"

    entry_type: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "ENTRY-TYPE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    event_group_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "EVENT-GROUP-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_major_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-MAJOR-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_minor_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-MINOR-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    min_major_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MIN-MAJOR-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    min_minor_version: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MIN-MINOR-VERSION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    service_instance_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SERVICE-INSTANCE-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    service_interface_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SERVICE-INTERFACE-ID",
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
