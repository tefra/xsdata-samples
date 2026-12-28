from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .numerical_value import NumericalValue
from .single_language_unit_names import SingleLanguageUnitNames

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class PrmCharNumericalContents:
    """
    This metaclass represents the fact that it is a numerical parameter.

    :ivar choice:
    :ivar prm_unit: This is the measurement unit. Note that due to the
        fact that Prm is also available outside of MSRSW / AUTOSAR, this
        is not a formal reference  to a unit.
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
        name = "PRM-CHAR-NUMERICAL-CONTENTS"

    choice: list[
        PrmCharNumericalContents.Abs
        | PrmCharNumericalContents.Tol
        | PrmCharNumericalContents.Min
        | PrmCharNumericalContents.Typ
        | PrmCharNumericalContents.Max
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ABS",
                    "type": ForwardRef("PrmCharNumericalContents.Abs"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "TOL",
                    "type": ForwardRef("PrmCharNumericalContents.Tol"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "MIN",
                    "type": ForwardRef("PrmCharNumericalContents.Min"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "TYP",
                    "type": ForwardRef("PrmCharNumericalContents.Typ"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "MAX",
                    "type": ForwardRef("PrmCharNumericalContents.Max"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            ),
            "max_occurs": 3,
        },
    )
    prm_unit: SingleLanguageUnitNames | None = field(
        default=None,
        metadata={
            "name": "PRM-UNIT",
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
    class Abs(NumericalValue):
        pass

    @dataclass(kw_only=True)
    class Tol(NumericalValue):
        pass

    @dataclass(kw_only=True)
    class Min(NumericalValue):
        pass

    @dataclass(kw_only=True)
    class Typ(NumericalValue):
        pass

    @dataclass(kw_only=True)
    class Max(NumericalValue):
        pass
