from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ipxact.models.address_block_ref import AddressBlockRef
from ipxact.models.alternate_register_ref import AlternateRegisterRef
from ipxact.models.bank_ref import BankRef
from ipxact.models.field_ref import FieldRef
from ipxact.models.memory_remap_ref import MemoryRemapRef
from ipxact.models.part_select import PartSelect
from ipxact.models.range import Range
from ipxact.models.register_file_ref import RegisterFileRef
from ipxact.models.register_ref import RegisterRef
from ipxact.models.sub_port_reference import SubPortReference

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class FieldMap:
    """
    Maps slices of this port to component field slices.

    :ivar field_slice: Reference to a register field slice
    :ivar sub_port_reference:
    :ivar part_select:
    :ivar mode_ref: A reference to a mode.
    :ivar id:
    """

    class Meta:
        name = "fieldMap"
        namespace = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"

    field_slice: FieldMap.FieldSlice = field(
        metadata={
            "name": "fieldSlice",
            "type": "Element",
        }
    )
    sub_port_reference: list[SubPortReference] = field(
        default_factory=list,
        metadata={
            "name": "subPortReference",
            "type": "Element",
        },
    )
    part_select: PartSelect | None = field(
        default=None,
        metadata={
            "name": "partSelect",
            "type": "Element",
        },
    )
    mode_ref: list[FieldMap.ModeRef] = field(
        default_factory=list,
        metadata={
            "name": "modeRef",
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
    class FieldSlice:
        address_space_ref_or_memory_map_ref_or_memory_remap_ref: list[
            FieldMap.FieldSlice.AddressSpaceRef
            | FieldMap.FieldSlice.MemoryMapRef
            | MemoryRemapRef
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "addressSpaceRef",
                        "type": ForwardRef(
                            "FieldMap.FieldSlice.AddressSpaceRef"
                        ),
                    },
                    {
                        "name": "memoryMapRef",
                        "type": ForwardRef("FieldMap.FieldSlice.MemoryMapRef"),
                    },
                    {
                        "name": "memoryRemapRef",
                        "type": MemoryRemapRef,
                    },
                ),
                "min_occurs": 1,
                "max_occurs": 2,
            },
        )
        bank_ref: list[BankRef] = field(
            default_factory=list,
            metadata={
                "name": "bankRef",
                "type": "Element",
            },
        )
        address_block_ref: AddressBlockRef = field(
            metadata={
                "name": "addressBlockRef",
                "type": "Element",
            }
        )
        register_file_ref: list[RegisterFileRef] = field(
            default_factory=list,
            metadata={
                "name": "registerFileRef",
                "type": "Element",
            },
        )
        register_ref: RegisterRef = field(
            metadata={
                "name": "registerRef",
                "type": "Element",
            }
        )
        alternate_register_ref: AlternateRegisterRef | None = field(
            default=None,
            metadata={
                "name": "alternateRegisterRef",
                "type": "Element",
            },
        )
        field_ref: FieldRef = field(
            metadata={
                "name": "fieldRef",
                "type": "Element",
            }
        )
        range: Range | None = field(
            default=None,
            metadata={
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class AddressSpaceRef:
            address_space_ref: str = field(
                metadata={
                    "name": "addressSpaceRef",
                    "type": "Attribute",
                }
            )

        @dataclass(kw_only=True)
        class MemoryMapRef:
            memory_map_ref: str = field(
                metadata={
                    "name": "memoryMapRef",
                    "type": "Attribute",
                }
            )

    @dataclass(kw_only=True)
    class ModeRef:
        value: str = field()
        priority: int = field(
            metadata={
                "type": "Attribute",
            }
        )
        id: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.w3.org/XML/1998/namespace",
                "id": True,
            },
        )
