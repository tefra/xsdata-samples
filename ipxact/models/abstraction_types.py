from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ipxact.models.configurable_library_ref_type import (
    ConfigurableLibraryRefType,
)
from ipxact.models.part_select import PartSelect
from ipxact.models.range import Range
from ipxact.models.unsigned_bit_vector_expression import (
    UnsignedBitVectorExpression,
)
from ipxact.models.vendor_extensions import VendorExtensions
from ipxact.models.view_ref import ViewRef

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class AbstractionTypes:
    """
    :ivar abstraction_type: The abstraction type/level of this
        interface. Refers to abstraction definition using vendor,
        library, name, version attributes along with any configurable
        element values needed to configure this abstraction. Bus
        definition can be found through a reference in this file.
    """

    class Meta:
        name = "abstractionTypes"
        namespace = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"

    abstraction_type: list[AbstractionTypes.AbstractionType] = field(
        default_factory=list,
        metadata={
            "name": "abstractionType",
            "type": "Element",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class AbstractionType:
        """
        :ivar view_ref: A reference to a view name in the file for which
            this type applies.
        :ivar abstraction_ref: Provides the VLNV of the abstraction
            type.
        :ivar port_maps: Listing of maps between component ports and bus
            ports.
        :ivar id:
        """

        view_ref: list[ViewRef] = field(
            default_factory=list,
            metadata={
                "name": "viewRef",
                "type": "Element",
            },
        )
        abstraction_ref: ConfigurableLibraryRefType = field(
            metadata={
                "name": "abstractionRef",
                "type": "Element",
            }
        )
        port_maps: AbstractionTypes.AbstractionType.PortMaps | None = field(
            default=None,
            metadata={
                "name": "portMaps",
                "type": "Element",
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

        @dataclass(kw_only=True)
        class PortMaps:
            """
            :ivar port_map: Maps a component's port to a port in a bus
                description. This is the logical to physical mapping.
                The logical pin comes from the bus interface and the
                physical pin from the component.
            """

            port_map: list[
                AbstractionTypes.AbstractionType.PortMaps.PortMap
            ] = field(
                default_factory=list,
                metadata={
                    "name": "portMap",
                    "type": "Element",
                    "min_occurs": 1,
                },
            )

            @dataclass(kw_only=True)
            class PortMap:
                """
                :ivar logical_port: Logical port from abstraction
                    definition
                :ivar physical_port_or_logical_tie_off:
                :ivar is_informative: When true, indicates that this
                    portMap element is for information purpose only.
                :ivar vendor_extensions:
                :ivar id:
                :ivar invert: Indicates that the connection between the
                    logical and physical ports should include an
                    inversion.
                """

                logical_port: AbstractionTypes.AbstractionType.PortMaps.PortMap.LogicalPort = field(
                    metadata={
                        "name": "logicalPort",
                        "type": "Element",
                    }
                )
                physical_port_or_logical_tie_off: (
                    AbstractionTypes.AbstractionType.PortMaps.PortMap.PhysicalPort
                    | UnsignedBitVectorExpression
                ) = field(
                    metadata={
                        "type": "Elements",
                        "choices": (
                            {
                                "name": "physicalPort",
                                "type": ForwardRef(
                                    "AbstractionTypes.AbstractionType.PortMaps.PortMap.PhysicalPort"
                                ),
                            },
                            {
                                "name": "logicalTieOff",
                                "type": UnsignedBitVectorExpression,
                            },
                        ),
                    }
                )
                is_informative: bool | None = field(
                    default=None,
                    metadata={
                        "name": "isInformative",
                        "type": "Element",
                        "empty_value": "false",
                    },
                )
                vendor_extensions: VendorExtensions | None = field(
                    default=None,
                    metadata={
                        "name": "vendorExtensions",
                        "type": "Element",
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
                invert: object = field(
                    default="false",
                    metadata={
                        "type": "Attribute",
                    },
                )

                @dataclass(kw_only=True)
                class LogicalPort:
                    """
                    :ivar name: Bus port name as specified inside the
                        abstraction definition
                    :ivar range:
                    :ivar id:
                    """

                    name: str = field(
                        metadata={
                            "type": "Element",
                        }
                    )
                    range: Range | None = field(
                        default=None,
                        metadata={
                            "type": "Element",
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

                @dataclass(kw_only=True)
                class PhysicalPort:
                    """
                    :ivar name: Component port name as specified inside
                        the model port section
                    :ivar part_select:
                    :ivar sub_port:
                    :ivar id:
                    """

                    name: str = field(
                        metadata={
                            "type": "Element",
                            "white_space": "collapse",
                            "pattern": r"^(?:[^\x00-9;-@\[-\^`{-\xbf\xd7\xf7\u0300-\u036f\u037e\u2000-\u200b\u200e-\u206f\u2190-\u2bff\u2ff0-\u3000\ue000-\uf8ff\ufdd0-\ufdef\ufffe\uffff\U000f0000-\U0010ffff][\w.\-:]*)$",
                        }
                    )
                    part_select: PartSelect | None = field(
                        default=None,
                        metadata={
                            "name": "partSelect",
                            "type": "Element",
                        },
                    )
                    sub_port: list[
                        AbstractionTypes.AbstractionType.PortMaps.PortMap.PhysicalPort.SubPort
                    ] = field(
                        default_factory=list,
                        metadata={
                            "name": "subPort",
                            "type": "Element",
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

                    @dataclass(kw_only=True)
                    class SubPort:
                        """
                        :ivar name: Component port subPort name as
                            specified inside the model port section
                        :ivar part_select:
                        :ivar id:
                        """

                        name: str = field(
                            metadata={
                                "type": "Element",
                                "white_space": "collapse",
                                "pattern": r"^(?:[^\x00-9;-@\[-\^`{-\xbf\xd7\xf7\u0300-\u036f\u037e\u2000-\u200b\u200e-\u206f\u2190-\u2bff\u2ff0-\u3000\ue000-\uf8ff\ufdd0-\ufdef\ufffe\uffff\U000f0000-\U0010ffff][\w.\-:]*)$",
                            }
                        )
                        part_select: PartSelect | None = field(
                            default=None,
                            metadata={
                                "name": "partSelect",
                                "type": "Element",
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
