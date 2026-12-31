from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ipxact.models.arrays import Arrays
from ipxact.models.description import Description
from ipxact.models.display_name import DisplayName
from ipxact.models.extended_vectors_type import ExtendedVectorsType
from ipxact.models.port_access_type_1 import PortAccessType1
from ipxact.models.port_wire_type import PortWireType
from ipxact.models.short_description import ShortDescription
from ipxact.models.struct_port_type_defs import StructPortTypeDefs
from ipxact.models.struct_type_group_interface import StructTypeGroupInterface
from ipxact.models.struct_type_group_struct import StructTypeGroupStruct
from ipxact.models.struct_type_group_union import StructTypeGroupUnion
from ipxact.models.vendor_extensions import VendorExtensions

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class SubPortType:
    """
    A port description, giving a name and an access type for high level
    ports.

    :ivar name: Unique name
    :ivar display_name:
    :ivar short_description:
    :ivar description:
    :ivar wire_or_structured:
    :ivar arrays:
    :ivar access: Port access characteristics.
    :ivar vendor_extensions:
    :ivar id:
    :ivar is_io: When present and set to 'true' identifies this port as
        being an I/O to the containing structure port type. Only valid
        for subPorts contained in a structured port with
        structType='interface'.
    """

    class Meta:
        name = "subPortType"

    name: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            "white_space": "collapse",
            "pattern": r"^(?:[^\x00-9;-@\[-\^`{-\xbf\xd7\xf7\u0300-\u036f\u037e\u2000-\u200b\u200e-\u206f\u2190-\u2bff\u2ff0-\u3000\ue000-\uf8ff\ufdd0-\ufdef\ufffe\uffff\U000f0000-\U0010ffff][\w.\-:]*)$",
        }
    )
    display_name: DisplayName | None = field(
        default=None,
        metadata={
            "name": "displayName",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    short_description: ShortDescription | None = field(
        default=None,
        metadata={
            "name": "shortDescription",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    description: Description | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    wire_or_structured: PortWireType | PortStructuredType = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "wire",
                    "type": PortWireType,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
                {
                    "name": "structured",
                    "type": ForwardRef("PortStructuredType"),
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
            ),
        }
    )
    arrays: Arrays | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    access: PortAccessType1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    vendor_extensions: VendorExtensions | None = field(
        default=None,
        metadata={
            "name": "vendorExtensions",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
            "id": True,
        },
    )
    is_io: bool | None = field(
        default=None,
        metadata={
            "name": "isIO",
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class PortStructuredType:
    """
    :ivar struct_or_union_or_interface:
    :ivar vectors: Vectored information.
    :ivar sub_ports:
    :ivar struct_port_type_defs:
    :ivar packed: When not present or set to 'true' indicates that this
        structured port is 'packed'. If present and set to 'false',
        indicates that this structured port is 'unpacked'.
    """

    class Meta:
        name = "portStructuredType"

    struct_or_union_or_interface: (
        StructTypeGroupStruct | StructTypeGroupUnion | StructTypeGroupInterface
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "struct",
                    "type": StructTypeGroupStruct,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
                {
                    "name": "union",
                    "type": StructTypeGroupUnion,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
                {
                    "name": "interface",
                    "type": StructTypeGroupInterface,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
            ),
        }
    )
    vectors: ExtendedVectorsType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    sub_ports: PortStructuredType.SubPorts | None = field(
        default=None,
        metadata={
            "name": "subPorts",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    struct_port_type_defs: StructPortTypeDefs = field(
        metadata={
            "name": "structPortTypeDefs",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        }
    )
    packed: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class SubPorts:
        sub_port: list[SubPortType] = field(
            default_factory=list,
            metadata={
                "name": "subPort",
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                "min_occurs": 1,
            },
        )
