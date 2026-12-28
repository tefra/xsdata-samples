from __future__ import annotations

from dataclasses import dataclass, field

from .crypto_service_key_subtypes_enum import CryptoServiceKeySubtypesEnum
from .positive_integer import PositiveInteger
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class IkePqPresharedKey:
    """
    Post-quantum pre-shared key ( PPK ) identified by post-quantum
    pre-shared key identifier ( PKK_ID ).

    :ivar pq_preshared_key_id: This attribute defines the post-quantum
        pre-shared key identifier for the referenced pqPresharedKey.
    :ivar pq_preshared_key_ref: Reference to PPK post-quantum pre-shared
        key.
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
        name = "IKE-PQ-PRESHARED-KEY"

    pq_preshared_key_id: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PQ-PRESHARED-KEY-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pq_preshared_key_ref: IkePqPresharedKey.PqPresharedKeyRef | None = field(
        default=None,
        metadata={
            "name": "PQ-PRESHARED-KEY-REF",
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
    class PqPresharedKeyRef(Ref):
        dest: CryptoServiceKeySubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
