from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .ike_pq_preshared_key import IkePqPresharedKey

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class LocalPqPresharedKeySupport:
    """
    Post-quantum pre-shared key configuration to support IETF RFC 8784 to
    ensure resistance against post-quantum attacks by combining a
    post-quantum pre-shared key (PPK) with the exchanged information (via
    e.g., DH/ECDH) during key derivation.

    :ivar ike_pq_preshared_keys: List of post-quantum pre-shared keys (
        PPK ) and their post-quantum pre-shared key identifiers (
        PKK_IDs ).
    :ivar remote_pq_preshared_key_mandatory_support: This boolean
        attribute defines whether the usage of the post-quantum pre-
        shared keys is mandatory or not for communication with the local
        node.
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
        name = "LOCAL-PQ-PRESHARED-KEY-SUPPORT"

    ike_pq_preshared_keys: (
        LocalPqPresharedKeySupport.IkePqPresharedKeys | None
    ) = field(
        default=None,
        metadata={
            "name": "IKE-PQ-PRESHARED-KEYS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    remote_pq_preshared_key_mandatory_support: Boolean | None = field(
        default=None,
        metadata={
            "name": "REMOTE-PQ-PRESHARED-KEY-MANDATORY-SUPPORT",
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
    class IkePqPresharedKeys:
        ike_pq_preshared_key: list[IkePqPresharedKey] = field(
            default_factory=list,
            metadata={
                "name": "IKE-PQ-PRESHARED-KEY",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
