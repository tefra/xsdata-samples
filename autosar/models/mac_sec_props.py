from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .mac_sec_fail_permissive_mode_enum import MacSecFailPermissiveModeEnum
from .mac_sec_local_kay_props import MacSecLocalKayProps
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class MacSecProps:
    """
    This meta-class allows to configure MACsec (Media access control
    security) and the MKA (MACsec Key Agreement) for the CouplingPort
    (PHY).

    :ivar auto_start: This attribute defines how the Port Access Entity
        (PAE) is started:

        * true := Autostart
        * false := Manual Start
    :ivar mac_sec_kay_config: Properties to configure the MKA instance
        (KaY) for a controlled CouplingPort (PaE).
    :ivar on_fail_permissive_mode: This attribute sets the behavior of
        the Port Access Entity in case MACsec does not succeed.
    :ivar on_fail_permissive_mode_timeout: Timeout in seconds to enable
        the controlled port in case onFailPermissiveMode is set to
        Timeout.
    :ivar sak_rekey_time_span: Time in seconds to trigger the rekey of
        an in use SAK (Static Secure Association key). If set to 0, the
        rekey will not be triggered after a time span.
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
        name = "MAC-SEC-PROPS"

    auto_start: Boolean | None = field(
        default=None,
        metadata={
            "name": "AUTO-START",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    mac_sec_kay_config: MacSecLocalKayProps | None = field(
        default=None,
        metadata={
            "name": "MAC-SEC-KAY-CONFIG",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    on_fail_permissive_mode: MacSecFailPermissiveModeEnum | None = field(
        default=None,
        metadata={
            "name": "ON-FAIL-PERMISSIVE-MODE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    on_fail_permissive_mode_timeout: TimeValue | None = field(
        default=None,
        metadata={
            "name": "ON-FAIL-PERMISSIVE-MODE-TIMEOUT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sak_rekey_time_span: TimeValue | None = field(
        default=None,
        metadata={
            "name": "SAK-REKEY-TIME-SPAN",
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
