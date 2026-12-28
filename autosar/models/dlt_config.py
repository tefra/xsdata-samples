from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .dlt_ecu_subtypes_enum import DltEcuSubtypesEnum
from .dlt_log_channel import DltLogChannel
from .global_time_domain_ref_conditional import GlobalTimeDomainRefConditional
from .ref import Ref
from .string import String

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DltConfig:
    """
    This element defines a Dlt configuration for a specific Ecu.

    :ivar dlt_ecu_id: This attribute defines the name of the ECU for use
        within the Dlt protocol.
    :ivar dlt_ecu_ref: Reference to the Ecu representation in the Log
        And Trace Template.
    :ivar dlt_log_channels: Describes the DltLogChannels that are
        configured for the log/trace message output
    :ivar global_time_domains: Reference to the GlobalTimeDomain this
        DltConfig shall be synchronized with This property was modified
        due to atpVariation (DirectedAssociationPattern).
    :ivar session_id_support: This attribute defines whether the
        sessionId is used or not.
    :ivar timestamp_support: This attribute defines whether a timestamp
        shall be added to the Dlt messages or not.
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
        name = "DLT-CONFIG"

    dlt_ecu_id: String | None = field(
        default=None,
        metadata={
            "name": "DLT-ECU-ID",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dlt_ecu_ref: DltConfig.DltEcuRef | None = field(
        default=None,
        metadata={
            "name": "DLT-ECU-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    dlt_log_channels: DltConfig.DltLogChannels | None = field(
        default=None,
        metadata={
            "name": "DLT-LOG-CHANNELS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    global_time_domains: DltConfig.GlobalTimeDomains | None = field(
        default=None,
        metadata={
            "name": "GLOBAL-TIME-DOMAINS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    session_id_support: Boolean | None = field(
        default=None,
        metadata={
            "name": "SESSION-ID-SUPPORT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    timestamp_support: Boolean | None = field(
        default=None,
        metadata={
            "name": "TIMESTAMP-SUPPORT",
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
    class DltEcuRef(Ref):
        dest: DltEcuSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class DltLogChannels:
        dlt_log_channel: list[DltLogChannel] = field(
            default_factory=list,
            metadata={
                "name": "DLT-LOG-CHANNEL",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )

    @dataclass(kw_only=True)
    class GlobalTimeDomains:
        global_time_domain_ref_conditional: list[
            GlobalTimeDomainRefConditional
        ] = field(
            default_factory=list,
            metadata={
                "name": "GLOBAL-TIME-DOMAIN-REF-CONDITIONAL",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
