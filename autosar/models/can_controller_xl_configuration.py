from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .positive_integer import PositiveInteger

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class CanControllerXlConfiguration:
    """
    This meta-class represents the CAN XL-specific controller attributes.

    :ivar error_signaling_enabled: Specifies if error signaling shall be
        enabled. This is not possible when the transceiver is switched
        to PWM mode (trcvPwmModeEnabled set to TRUE).

        TRUE: Error signaling shall be enabled.

        FALSE: Error signaling shall be disabled.
    :ivar prop_seg: Specifies propagation delay in time quantas.
    :ivar pwm_l: Specifies the PWM long phase length.
    :ivar pwm_o: Specifies the PWM time offset.
    :ivar pwm_s: Specifies the PWM short phase length.
    :ivar ssp_offset: Specifies the Transmitter Delay Compensation
        Offset in minimum time quanta. Transmitter Delay Compensation
        Offset is used to adjust the position of the Secondary Sample
        Point (SSP), relative to the beginning of the received bit. If
        this parameter is configured, the Transmitter Delay Compensation
        is done by measurement of the CAN controller. If not specified
        Transmitter Delay Compensation is disabled.
    :ivar sync_jump_width: Specifies the synchronization jump width for
        the controller in time quantas.
    :ivar time_seg_1: Specifies phase segment 1 in time quantas.
    :ivar time_seg_2: Specifies phase segment 2 in time quantas.
    :ivar trcv_pwm_mode_enabled: Specifies if the transceiver shall be
        set to the PWM mode.

        TRUE: The transceiver shall be switched to PWM mode.

        FALSE: The transceiver shall work in classic CAN mode.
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
        name = "CAN-CONTROLLER-XL-CONFIGURATION"

    error_signaling_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "ERROR-SIGNALING-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    prop_seg: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PROP-SEG",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pwm_l: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PWM-L",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pwm_o: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PWM-O",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    pwm_s: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "PWM-S",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    ssp_offset: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SSP-OFFSET",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    sync_jump_width: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "SYNC-JUMP-WIDTH",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    time_seg_1: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "TIME-SEG-1",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    time_seg_2: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "TIME-SEG-2",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    trcv_pwm_mode_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "TRCV-PWM-MODE-ENABLED",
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
