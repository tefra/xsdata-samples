from __future__ import annotations

from dataclasses import dataclass, field

from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DiagnosticExternalAuthenticationIdentification:
    """
    This meta-class represents the ability to support the authentication of
    diagnostic clients.

    :ivar source_address_code: This attribute represents the value to
        exactly match after applying the mask to the source address of a
        client's request.
    :ivar source_address_mask: This attribute represents the mask to
        apply to the source address of a client's request.
    :ivar source_address_range_end: The source address defines the
        logical address of the tester that starts the communication.
        This element is able to define a source address range (without
        gaps) with the two attributes sourceAddressRangeStart and
        sourceAddressRangeEnd.  This attribute defines the end of the
        range.
    :ivar source_address_range_start: The source address defines the
        logical address of the tester that starts the communication.
        This element is able to define a source address range (without
        gaps) with the two attributes sourceAddressRangeStart and
        sourceAddressRangeEnd.  This attribute defines the start of the
        range.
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
        name = "DIAGNOSTIC-EXTERNAL-AUTHENTICATION-IDENTIFICATION"

    source_address_code: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SOURCE-ADDRESS-CODE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_address_mask: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SOURCE-ADDRESS-MASK",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_address_range_end: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SOURCE-ADDRESS-RANGE-END",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    source_address_range_start: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SOURCE-ADDRESS-RANGE-START",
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
