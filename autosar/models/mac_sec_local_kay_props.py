from __future__ import annotations

from dataclasses import dataclass, field

from .mac_address_string import MacAddressString
from .mac_sec_global_kay_props_subtypes_enum import (
    MacSecGlobalKayPropsSubtypesEnum,
)
from .mac_sec_kay_participant_subtypes_enum import (
    MacSecKayParticipantSubtypesEnum,
)
from .mac_sec_role_enum import MacSecRoleEnum
from .positive_integer import PositiveInteger
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class MacSecLocalKayProps:
    """
    Configuration of the MAC Security Key Agreement Entity (KaY).

    :ivar destination_mac_address: This attribute defines the
        destination MAC Address that is used to calculate the ICV
        (Integrity Check Value).
    :ivar global_kay_props_ref: Reference to properties that are shared
        between MAC Security Key Agreement Entities.
    :ivar key_server_priority: This attribute defines the  key-server
        priority.
    :ivar mka_participant_refs: Reference to MKA participant settings
        supported on the CouplingPort.
    :ivar role: Role of the MAC Security Key Agreement Entity
    :ivar source_mac_address: This attribute defines the source MAC
        Address that is used to calculate the ICV (Integrity Check
        Value).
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
        name = "MAC-SEC-LOCAL-KAY-PROPS"

    destination_mac_address: MacAddressString | None = field(
        default=None,
        metadata={
            "name": "DESTINATION-MAC-ADDRESS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    global_kay_props_ref: MacSecLocalKayProps.GlobalKayPropsRef | None = field(
        default=None,
        metadata={
            "name": "GLOBAL-KAY-PROPS-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    key_server_priority: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "KEY-SERVER-PRIORITY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    mka_participant_refs: MacSecLocalKayProps.MkaParticipantRefs | None = (
        field(
            default=None,
            metadata={
                "name": "MKA-PARTICIPANT-REFS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
    )
    role: MacSecRoleEnum | None = field(
        default=None,
        metadata={
            "name": "ROLE",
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
    class GlobalKayPropsRef(Ref):
        dest: MacSecGlobalKayPropsSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class MkaParticipantRefs:
        mka_participant_ref: list[
            MacSecLocalKayProps.MkaParticipantRefs.MkaParticipantRef
        ] = field(
            default_factory=list,
            metadata={
                "name": "MKA-PARTICIPANT-REF",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

        @dataclass(kw_only=True)
        class MkaParticipantRef(Ref):
            dest: MacSecKayParticipantSubtypesEnum = field(
                metadata={
                    "name": "DEST",
                    "type": "Attribute",
                }
            )
