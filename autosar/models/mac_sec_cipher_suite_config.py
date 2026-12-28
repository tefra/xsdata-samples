from __future__ import annotations

from dataclasses import dataclass, field

from .positive_integer import PositiveInteger
from .string import String

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class MacSecCipherSuiteConfig:
    """
    This meta-class defines the cipher suite configuration to use with
    MACsec. cipherSuitePriority is present in case the MKA instance acts as
    a Key Server to select the cipher suite to use for MACsec.

    :ivar cipher_suite: Cipher Suite to use for MACsec.
    :ivar cipher_suite_priority: In case the MKA instance acts as a Key
        Server, the priority is used to select the Cipher Suite to use
        with MACsec from the supported Ciphers.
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
        name = "MAC-SEC-CIPHER-SUITE-CONFIG"

    cipher_suite: String | None = field(
        default=None,
        metadata={
            "name": "CIPHER-SUITE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    cipher_suite_priority: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "CIPHER-SUITE-PRIORITY",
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
