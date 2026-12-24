from __future__ import annotations

from dataclasses import dataclass, field

from .boolean import Boolean
from .time_value import TimeValue

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ReceptionComSpecProps:
    """
    This meta-class defines a set of reception attributes which the
    application software is assumed to implement.

    :ivar com_handler_task_mapping_enabled: This attribute defines
        whether the ComHandler Task Mapping is activated or deactivated.
    :ivar data_update_period: This attribute defines the period in which
        the application shall check for updated data. This attribute is
        used for the configuration of the E2E protection, but may also
        indicate a general data reception period.
    :ivar invalid_value_bitfield_errors_enabled: This attribute defines
        whether the  the invalid value error bitfield shall be used
        which contains the information of invalid value errors of the
        direct child elements of the enclosing structure and not of
        elements of sub-structures.
    :ivar out_of_range_bitfield_errors_enabled: This attribute defines
        whether the  the out-of-range error bitfield shall be used which
        contains the information of out-of-range errors of the direct
        child elements of the enclosing structure and not of elements of
        sub-structures.
    :ivar timeout: This attribute defines the time interval after which
        the application shall assume that the to be received data
        reception has timed out, i.e. the respective data has not been
        received for that amount of time.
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
        name = "RECEPTION-COM-SPEC-PROPS"

    com_handler_task_mapping_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "COM-HANDLER-TASK-MAPPING-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    data_update_period: TimeValue | None = field(
        default=None,
        metadata={
            "name": "DATA-UPDATE-PERIOD",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    invalid_value_bitfield_errors_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "INVALID-VALUE-BITFIELD-ERRORS-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    out_of_range_bitfield_errors_enabled: Boolean | None = field(
        default=None,
        metadata={
            "name": "OUT-OF-RANGE-BITFIELD-ERRORS-ENABLED",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    timeout: TimeValue | None = field(
        default=None,
        metadata={
            "name": "TIMEOUT",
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
            "pattern": r"([0-9]{4}-[0-9]{2}-[0-9]{2})(T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|([+\-][0-9]{2}:[0-9]{2})))?",
        },
    )
