from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .float_mod import Float
from .integer import Integer
from .positive_integer import PositiveInteger
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class CanControllerXlConfigurationRequirements:
    """
    This element allows the specification of ranges for the CAN XL
    configuration parameters.

    These ranges are taken as requirements and have to be respected by the
    ECU developer.

    :ivar error_signaling_enabled: Specifies if error signaling shall be
        enabled. This is not possible when the transceiver is switched
        to PWM mode (trcvPwmModeEnabled set to TRUE).

        TRUE: Error signaling shall be enabled.

        FALSE: Error signaling shall be disabled.
    :ivar max_number_of_time_quanta_per_bit: Maximum number of time
        quanta in the bit time.
    :ivar max_pwm_l: Specifies the maximum PWM long phase length.
    :ivar max_pwm_o: Specifies the maximum PWM time offset.
    :ivar max_pwm_s: Specifies the maximum PWM short phase length.
    :ivar max_sample_point: The max. value of the sample point as a
        percentage of the total bit time.
    :ivar max_sync_jump_width: The max. Synchronization Jump Width value
        as a percentage of the total bit time. The (Re-)Synchronization
        Jump Width (SJW) defines how far a resynchronization may move
        the Sample Point inside the limits defined by the Phase Buffer
        Segments to compensate for edge phase errors.
    :ivar max_trcv_delay_compensation_offset: Specifies the maximum
        Transceiver Delay Compensation Offset in seconds. If not
        specified Transceiver Delay Compensation is disabled.
    :ivar min_number_of_time_quanta_per_bit: Minimum number of time
        quanta in the bit time.
    :ivar min_pwm_l: Specifies the minimum PWM long phase length.
    :ivar min_pwm_o: Specifies the minimum PWM time offset.
    :ivar min_pwm_s: Specifies the minimum PWM short phase length.
    :ivar min_sample_point: The min. value of the sample point as a
        percentage of the total bit time.
    :ivar min_sync_jump_width: The min. Synchronization Jump Width value
        as a percentage of the total bit time. The (Re-)Synchronization
        Jump Width (SJW) defines how far a resynchronization may move
        the Sample Point inside the limits defined by the Phase Buffer
        Segments to compensate for edge phase errors.
    :ivar min_trcv_delay_compensation_offset: Specifies the minimum
        Transceiver Delay Compensation Offset in seconds. If not
        specified Transceiver Delay Compensation is disabled.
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
        name = "CAN-CONTROLLER-XL-CONFIGURATION-REQUIREMENTS"

    error_signaling_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "ERROR-SIGNALING-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_number_of_time_quanta_per_bit: Integer | None = field(
        default=None,
        metadata={
            "name": "MAX-NUMBER-OF-TIME-QUANTA-PER-BIT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_pwm_l: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-PWM-L",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_pwm_o: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-PWM-O",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_pwm_s: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MAX-PWM-S",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_sample_point: Float | None = field(
        default=None,
        metadata={
            "name": "MAX-SAMPLE-POINT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_sync_jump_width: Float | None = field(
        default=None,
        metadata={
            "name": "MAX-SYNC-JUMP-WIDTH",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    max_trcv_delay_compensation_offset: TimeValue | None = field(
        default=None,
        metadata={
            "name": "MAX-TRCV-DELAY-COMPENSATION-OFFSET",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    min_number_of_time_quanta_per_bit: Integer | None = field(
        default=None,
        metadata={
            "name": "MIN-NUMBER-OF-TIME-QUANTA-PER-BIT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    min_pwm_l: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MIN-PWM-L",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    min_pwm_o: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MIN-PWM-O",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    min_pwm_s: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "MIN-PWM-S",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    min_sample_point: Float | None = field(
        default=None,
        metadata={
            "name": "MIN-SAMPLE-POINT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    min_sync_jump_width: Float | None = field(
        default=None,
        metadata={
            "name": "MIN-SYNC-JUMP-WIDTH",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    min_trcv_delay_compensation_offset: TimeValue | None = field(
        default=None,
        metadata={
            "name": "MIN-TRCV-DELAY-COMPENSATION-OFFSET",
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
