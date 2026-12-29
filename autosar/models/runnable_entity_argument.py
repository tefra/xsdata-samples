from __future__ import annotations

from dataclasses import dataclass, field

from .argument_direction_enum import ArgumentDirectionEnum
from .c_identifier import CIdentifier
from .implementation_data_type_subtypes_enum import (
    ImplementationDataTypeSubtypesEnum,
)
from .ref import Ref
from .server_argument_impl_policy_enum import ServerArgumentImplPolicyEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class RunnableEntityArgument:
    """
    This meta-class represents the ability to provide specific information
    regarding the arguments to a RunnableEntity.

    :ivar direction: This attribute denotes the direction of the
        argument.
    :ivar implementation_data_type_ref: This reference represents the
        implementationDataType used to type the RunnableEntityArgument
        if the RunnableEntityArgument represents an argument of a
        ClientServerOperation, rather than a port-defined argument
        value.
    :ivar server_argument_impl_policy: This attribute defines how the
        argument type of the server's RunnableEntity is implemented.

        If the attribute is not defined this has the same semantics as
        if the attribute is set to the value useArgumentType for
        primitive arguments and structures.
    :ivar symbol: This represents the symbol to be generated into the
        actual signature on the level of the C programming language.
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
        name = "RUNNABLE-ENTITY-ARGUMENT"

    direction: ArgumentDirectionEnum | None = field(
        default=None,
        metadata={
            "name": "DIRECTION",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    implementation_data_type_ref: (
        RunnableEntityArgument.ImplementationDataTypeRef | None
    ) = field(
        default=None,
        metadata={
            "name": "IMPLEMENTATION-DATA-TYPE-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    server_argument_impl_policy: ServerArgumentImplPolicyEnum | None = field(
        default=None,
        metadata={
            "name": "SERVER-ARGUMENT-IMPL-POLICY",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    symbol: CIdentifier | None = field(
        default=None,
        metadata={
            "name": "SYMBOL",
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
    class ImplementationDataTypeRef(Ref):
        dest: ImplementationDataTypeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
