from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

__NAMESPACE__ = "http://www.springframework.org/schema/tool"


class AnnotationKind(StrEnum):
    REF = "ref"
    DIRECT = "direct"


class AssignableToTypeRestriction(StrEnum):
    BOTH = "both"
    INTERFACE_ONLY = "interface-only"
    CLASS_ONLY = "class-only"


@dataclass(kw_only=True)
class ExpectedMethodType:
    """
    :ivar type_value: Defines an XPath query that can be executed
        against the node annotated with this type to determine the class
        for which the this method is valid
    :ivar type_ref: Defines an XPath query that can be executed against
        the node annotated with this type to determine a referenced bean
        (by id or alias) for which the given method is valid
    :ivar expression: Defines an AspectJ method execution pointcut
        expressions that matches valid methods
    """

    class Meta:
        name = "expectedMethodType"

    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    type_ref: str | None = field(
        default=None,
        metadata={
            "name": "type-ref",
            "type": "Attribute",
        },
    )
    expression: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ExportsType:
    """
    Indicates that an annotated type exports an application visible
    component.

    :ivar type_value: The type of the exported component. May be null if
        the type is not known until runtime.
    :ivar identifier: Defines an XPath query that can be executed
        against the node annotated with this type to determine the
        identifier of any exported component.
    """

    class Meta:
        name = "exportsType"

    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    identifier: str = field(
        default="@id",
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class RegistersScopeType:
    """
    :ivar name: Defines the name of a custom bean scope that the
        annotated type registers, for example, "conversation". Such a
        scope will be available in addition to the standard "singleton"
        and "prototype" scopes (plus "request", "session" and
        "globalSession" in a web application environment).
    """

    class Meta:
        name = "registersScopeType"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class TypedParameterType:
    class Meta:
        name = "typedParameterType"

    type_value: str = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class AssignableToType:
    class Meta:
        name = "assignableToType"

    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    restriction: AssignableToTypeRestriction = field(
        default=AssignableToTypeRestriction.BOTH,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Annotation:
    class Meta:
        name = "annotation"
        namespace = "http://www.springframework.org/schema/tool"

    expected_type: TypedParameterType | None = field(
        default=None,
        metadata={
            "name": "expected-type",
            "type": "Element",
        },
    )
    assignable_to: AssignableToType | None = field(
        default=None,
        metadata={
            "name": "assignable-to",
            "type": "Element",
        },
    )
    exports: list[ExportsType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    registers_scope: list[RegistersScopeType] = field(
        default_factory=list,
        metadata={
            "name": "registers-scope",
            "type": "Element",
        },
    )
    expected_method: list[ExpectedMethodType] = field(
        default_factory=list,
        metadata={
            "name": "expected-method",
            "type": "Element",
        },
    )
    kind: AnnotationKind = field(
        default=AnnotationKind.DIRECT,
        metadata={
            "type": "Attribute",
        },
    )
