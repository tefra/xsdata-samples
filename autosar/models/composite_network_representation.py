from __future__ import annotations

from dataclasses import dataclass, field

from .application_composite_element_in_port_interface_instance_ref import (
    ApplicationCompositeElementInPortInterfaceInstanceRef,
)
from .sw_data_def_props import SwDataDefProps

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


@dataclass(kw_only=True)
class CompositeNetworkRepresentation:
    """
    This meta-class is used to define the network representation of leaf
    elements of composite application data types.

    :ivar leaf_element_iref: This represents that leaf element of an
        application composite data type.
    :ivar network_representation: The SwDataDefProps owned by the
        CompositeNetworkRepresentation are used to define the network
        representation of the leaf element of an
        ApplicationCompositeDataType. This aggregation contains a
        variation point although it is not variant. Therefore, this
        variation point shall not exist in models. See constr_2638.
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
        name = "COMPOSITE-NETWORK-REPRESENTATION"

    leaf_element_iref: (
        ApplicationCompositeElementInPortInterfaceInstanceRef | None
    ) = field(
        default=None,
        metadata={
            "name": "LEAF-ELEMENT-IREF",
            "type": "Element",
            "namespace": "http://autosar.org/schema/r4.0",
        },
    )
    network_representation: SwDataDefProps | None = field(
        default=None,
        metadata={
            "name": "NETWORK-REPRESENTATION",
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
