from __future__ import annotations

from dataclasses import dataclass, field

from .numerical_value import NumericalValue
from .numerical_value_variation_point import NumericalValueVariationPoint
from .verbatim_string import VerbatimString

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class CompuConst:
    """
    This meta-class represents the fact that the value of a computation
    method scale is constant.

    :ivar vf_or_v_or_vt:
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
        name = "COMPU-CONST"

    vf_or_v_or_vt: (
        NumericalValueVariationPoint | NumericalValue | VerbatimString | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "VF",
                    "type": NumericalValueVariationPoint,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "V",
                    "type": NumericalValue,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "VT",
                    "type": VerbatimString,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            ),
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
