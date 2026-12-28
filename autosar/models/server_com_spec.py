from __future__ import annotations

from dataclasses import dataclass, field

from .client_server_operation_subtypes_enum import (
    ClientServerOperationSubtypesEnum,
)
from .end_to_end_transformation_com_spec_props import (
    EndToEndTransformationComSpecProps,
)
from .field_subtypes_enum import FieldSubtypesEnum
from .positive_integer import PositiveInteger
from .ref import Ref
from .user_defined_transformation_com_spec_props import (
    UserDefinedTransformationComSpecProps,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class ServerComSpec:
    """
    '''begin restrict to CP''' Communication attributes for a server port
    (PPortPrototype and ClientServerInterface). '''end restrict to CP'''
    '''begin restrict to AP''' Server-specific communication attributes
    (PPortPrototype typed by ServiceInterface) that are relevant for
    methods and field getters and setters. '''end restrict to AP'''.

    :ivar getter_ref: The existence of this reference indicates that the
        ServerComSpec refers to the getter of a Field.
    :ivar operation_ref: Operation these communication attributes apply
        to.
    :ivar queue_length: '''begin restrict to CP''' Length of call queue
        on the server side. The queue is implemented by the RTE. The
        value shall be greater or equal to 1. Setting the value of
        queueLength to 1 implies that incoming requests are rejected
        while another request that arrived earlier is being processed.
        '''end restrict to CP''' '''begin restrict to AP''' Length of
        call queue on the server side. '''end restrict to AP'''
    :ivar setter_ref: The existence of this reference indicates that the
        ServerComSpec refers to the setter of a Field.
    :ivar transformation_com_spec_propss: This references the
        TransformationComSpecProps which define port-specific
        configuration for data transformation.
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
        name = "SERVER-COM-SPEC"

    getter_ref: ServerComSpec.GetterRef | None = field(
        default=None,
        metadata={
            "name": "GETTER-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    operation_ref: ServerComSpec.OperationRef | None = field(
        default=None,
        metadata={
            "name": "OPERATION-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    queue_length: PositiveInteger | None = field(
        default=None,
        metadata={
            "name": "QUEUE-LENGTH",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    setter_ref: ServerComSpec.SetterRef | None = field(
        default=None,
        metadata={
            "name": "SETTER-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    transformation_com_spec_propss: (
        ServerComSpec.TransformationComSpecPropss | None
    ) = field(
        default=None,
        metadata={
            "name": "TRANSFORMATION-COM-SPEC-PROPSS",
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
    class GetterRef(Ref):
        dest: FieldSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class OperationRef(Ref):
        dest: ClientServerOperationSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class SetterRef(Ref):
        dest: FieldSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class TransformationComSpecPropss:
        end_to_end_transformation_com_spec_props_or_user_defined_transformation_com_spec_props: list[
            EndToEndTransformationComSpecProps
            | UserDefinedTransformationComSpecProps
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "END-TO-END-TRANSFORMATION-COM-SPEC-PROPS",
                        "type": EndToEndTransformationComSpecProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                    {
                        "name": "USER-DEFINED-TRANSFORMATION-COM-SPEC-PROPS",
                        "type": UserDefinedTransformationComSpecProps,
                        "namespace": "http://autosar.org/schema/r4.0",
                    },
                ),
            },
        )
