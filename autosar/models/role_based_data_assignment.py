from __future__ import annotations

from dataclasses import dataclass, field

from .admin_data import VariationPoint
from .autosar_parameter_ref import AutosarParameterRef
from .autosar_variable_ref import AutosarVariableRef
from .identifier import Identifier
from .per_instance_memory_subtypes_enum import PerInstanceMemorySubtypesEnum
from .ref import Ref

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class RoleBasedDataAssignment:
    """
    This class specifies an assignment of a role to a particular data
    object in either

    * the SwcInternalBehavior of a software component (or in the
      BswInternalBehavior of a BSW module or BSW cluster) in the context of
      an AUTOSAR Service or
    * an NvBlockDescriptor to sort out the assignment of event-based
      writing strategies to data elements in a PortPrototype.

    With this assignment, the role of the data can be mapped to a
    DataPrototype that is used in the context of the definition of a
    specific ServiceNeeds or NvBlockDescriptor, so that a tool is able to
    create the correct access or writing strategy.

    :ivar role: This is the role of the assigned data in the given
        context.

        Possible values need to be specified on M1 level. Additionally
        the TPS Software Component Template provides a list of
        applicable roles for various service dependencies and service
        use cases in chapter 13 "Service Dependencies and Service Use
        Cases" (e.g., ramBlock in case of the needs for a permanent RAM
        block).
    :ivar used_data_element: The VariableDataPrototype used in this
        role, e.g.

        * Permanent RAM Block of an NVRAM Block which shall belong to
          the same SwcInternalBehavior or BswInternalBehavior.
        * In the role signalBasedDiagnostics it has to refer to a
          VariableDataPrototype in a SenderReceiverInterface or a
          NvDataInterface.
    :ivar used_parameter_element: The ParameterDataPrototype used in
        this role, e.g.

        * ROM Block of an NVRAM Block. It shall belong to the same
          SwcInternalBehavior or BswInternalbehavior.
        * In the role signalBasedDiagnostics it has to refer to a
          ParameterDataPrototype in a ParameterInterface.
    :ivar used_pim_ref: The (untyped) PerInstanceMemory used in this
        role (e.g. as a Permanent RAM Block for an NVRAM Block).
    :ivar variation_point: This element was generated/modified due to an
        atpVariation stereotype. Applicable for:
        BswServiceDependency.assignedData Applicable for:
        SwcServiceDependency.assignedData Not Applicable for:
        NvBlockDescriptor.writingStrategy Not Applicable for:
        NvBlockDescriptor.writingStrategyRole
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
        name = "ROLE-BASED-DATA-ASSIGNMENT"

    role: Identifier | None = field(
        default=None,
        metadata={
            "name": "ROLE",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    used_data_element: AutosarVariableRef | None = field(
        default=None,
        metadata={
            "name": "USED-DATA-ELEMENT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    used_parameter_element: AutosarParameterRef | None = field(
        default=None,
        metadata={
            "name": "USED-PARAMETER-ELEMENT",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    used_pim_ref: RoleBasedDataAssignment.UsedPimRef | None = field(
        default=None,
        metadata={
            "name": "USED-PIM-REF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    variation_point: VariationPoint | None = field(
        default=None,
        metadata={
            "name": "VARIATION-POINT",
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
    class UsedPimRef(Ref):
        dest: PerInstanceMemorySubtypesEnum = field(
            metadata={
                "name": "DEST",
                "type": "Attribute",
            }
        )
