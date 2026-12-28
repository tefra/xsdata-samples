from __future__ import annotations

from dataclasses import dataclass, field

from .abstract_class_tailoring import (
    AbstractClassTailoring,
    ConcreteClassTailoring,
)
from .constraint_tailoring import ConstraintTailoring

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DataFormatTailoring:
    """
    This class collects all rules that tailor the AUTOSAR templates for a
    specific data exchange point.

    :ivar class_tailorings: Specification of tailorings of Meta Classes
    :ivar constraint_tailorings: Specification of tailorings of
        Constraints that are not explicitly owned by any Meta-Class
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
        name = "DATA-FORMAT-TAILORING"

    class_tailorings: DataFormatTailoring.ClassTailorings | None = field(
        default=None,
        metadata={
            "name": "CLASS-TAILORINGS",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    constraint_tailorings: DataFormatTailoring.ConstraintTailorings | None = (
        field(
            default=None,
            metadata={
                "name": "CONSTRAINT-TAILORINGS",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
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
    class ClassTailorings:
        abstract_class_tailoring_or_concrete_class_tailoring: list[
            AbstractClassTailoring | ConcreteClassTailoring
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "ABSTRACT-CLASS-TAILORING",
                        "type": AbstractClassTailoring,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "CONCRETE-CLASS-TAILORING",
                        "type": ConcreteClassTailoring,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )

    @dataclass(kw_only=True)
    class ConstraintTailorings:
        constraint_tailoring: list[ConstraintTailoring] = field(
            default_factory=list,
            metadata={
                "name": "CONSTRAINT-TAILORING",
                "type": "Element",
                "namespace": "http://autosar.org/schema/r4.0",
            },
        )
