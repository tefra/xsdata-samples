from __future__ import annotations

from dataclasses import dataclass, field

from .handle_invalid_enum import HandleInvalidEnum
from .ref import Ref
from .variable_data_prototype_subtypes_enum import (
    VariableDataPrototypeSubtypesEnum,
)

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class InvalidationPolicy:
    """
    Specifies whether the component can actively invalidate a particular
    [ARMetaClassRole{dataElement}{SenderReceiverInterface}].

    If no [ARMetaClassRole{invalidationPolicy}{SenderReceiverInterface}]
    points to a [ARMetaClassRole{dataElement}{SenderReceiverInterface}]
    this is considered to yield the identical result as if the
    [ARMetaClassRole{handleInvalid}{InvalidationPolicy}] attribute was set
    to [ARMetaClassRole{dontInvalidate}{HandleInvalidEnum}].

    :ivar data_element_ref: Reference to the
        [ARMetaClassRole{dataElement}{SenderReceiverInterface}] for
        which the [ARTechTerm{InvalidationPolicy}] applies.
    :ivar handle_invalid: This attribute controls how invalidation is
        applied to the dataElement.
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
        name = "INVALIDATION-POLICY"

    data_element_ref: InvalidationPolicy.DataElementRef | None = field(
        default=None,
        metadata={
            "name": "DATA-ELEMENT-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    handle_invalid: HandleInvalidEnum | None = field(
        default=None,
        metadata={
            "name": "HANDLE-INVALID",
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

    @dataclass(kw_only=True)
    class DataElementRef(Ref):
        dest: VariableDataPrototypeSubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
