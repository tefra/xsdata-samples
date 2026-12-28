from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from .admin_data import DocumentationBlock
from .numerical_value import NumericalValue
from .single_language_unit_names import SingleLanguageUnitNames
from .string import String

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class PrmChar:
    """
    This metaclass represents the ability to express the characteristics of
    one particular parameter.

    It can be exressed as numerical or as text parameter (provided as
    subclasses of PrmCharContents).

    :ivar cond: This represents the particular conditions under which
        the parameter characteristic is valid.
    :ivar choice:
    :ivar remark: This represents further remarks about the particular
        parameter characteristics.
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
        name = "PRM-CHAR"

    cond: DocumentationBlock | None = field(
        default=None,
        metadata={
            "name": "COND",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    choice: list[
        PrmChar.Abs
        | PrmChar.Tol
        | PrmChar.Min
        | PrmChar.Typ
        | PrmChar.Max
        | SingleLanguageUnitNames
        | String
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ABS",
                    "type": ForwardRef("PrmChar.Abs"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "TOL",
                    "type": ForwardRef("PrmChar.Tol"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "MIN",
                    "type": ForwardRef("PrmChar.Min"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "TYP",
                    "type": ForwardRef("PrmChar.Typ"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "MAX",
                    "type": ForwardRef("PrmChar.Max"),
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "PRM-UNIT",
                    "type": SingleLanguageUnitNames,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
                {
                    "name": "TEXT",
                    "type": String,
                    "namespace": "http://autosar.org/schema/r4.0",
                },
            ),
            "max_occurs": 4,
        },
    )
    remark: DocumentationBlock | None = field(
        default=None,
        metadata={
            "name": "REMARK",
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
