from __future__ import annotations

from dataclasses import dataclass, field

from .cse_code_type_string import CseCodeTypeString
from .integer import Integer

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class MultidimensionalTime:
    """
    Specifies a time value based on [cite{ASAM-MCD-2MC-ASAP2}] see
    [TPS_GST_00354].

    :ivar cse_code: Specifies the time base by means of CSE codes.
    :ivar cse_code_factor: The scaling factor for the time value based
        on the specified CSE code.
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
        name = "MULTIDIMENSIONAL-TIME"

    cse_code: CseCodeTypeString | None = field(
        default=None,
        metadata={
            "name": "CSE-CODE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    cse_code_factor: Integer | None = field(
        default=None,
        metadata={
            "name": "CSE-CODE-FACTOR",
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
