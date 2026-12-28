from __future__ import annotations

from dataclasses import dataclass, field

from .argument_direction_enum import ArgumentDirectionEnum
from .boolean import Boolean
from .variable_data_prototype import VariableDataPrototype

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class DiagnosticSovdAccessArgument:
    """
    This meta-class represents a single data element used in the context of
    reading or writing data using SOVD.

    :ivar content_object: This aggregation represents the ability to
        specify further information about the argument. This aggregation
        contains a variation point although it is not variant.
        Therefore, this variation point shall not exist in models. See
        constr_2638.
    :ivar direction: This attribute specifies the direction of the
        argument.
    :ivar is_optional: This attribute defines whether the enclosing
        DiagnosticSovdAccessArgument is considered optional in the
        context of reading or writing data using SOVD.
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
        name = "DIAGNOSTIC-SOVD-ACCESS-ARGUMENT"

    content_object: VariableDataPrototype | None = field(
        default=None,
        metadata={
            "name": "CONTENT-OBJECT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    direction: ArgumentDirectionEnum | None = field(
        default=None,
        metadata={
            "name": "DIRECTION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    is_optional: Boolean | None = field(
        default=None,
        metadata={
            "name": "IS-OPTIONAL",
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
