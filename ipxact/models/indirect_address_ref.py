from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ipxact.models.address_block_ref import AddressBlockRef
from ipxact.models.alternate_register_ref import AlternateRegisterRef
from ipxact.models.bank_ref import BankRef
from ipxact.models.field_ref import FieldRef
from ipxact.models.memory_remap_ref import MemoryRemapRef
from ipxact.models.register_file_ref import RegisterFileRef
from ipxact.models.register_ref import RegisterRef

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class IndirectAddressRef:
    """
    A reference to a field used for addressing the indirectly accessible
    memoryMap.
    """

    class Meta:
        name = "indirectAddressRef"
        namespace = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"

    address_space_ref_or_memory_map_ref_or_memory_remap_ref: list[
        IndirectAddressRef.AddressSpaceRef
        | IndirectAddressRef.MemoryMapRef
        | MemoryRemapRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "addressSpaceRef",
                    "type": ForwardRef("IndirectAddressRef.AddressSpaceRef"),
                },
                {
                    "name": "memoryMapRef",
                    "type": ForwardRef("IndirectAddressRef.MemoryMapRef"),
                },
                {
                    "name": "memoryRemapRef",
                    "type": MemoryRemapRef,
                },
            ),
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
    address_block_ref: AddressBlockRef | None = field(
        default=None,
        metadata={
            "name": "addressBlockRef",
            "type": "Element",
        },
    )
    register_file_ref: list[RegisterFileRef] = field(
        default_factory=list,
        metadata={
            "name": "registerFileRef",
            "type": "Element",
        },
    )
    register_ref: RegisterRef | None = field(
        default=None,
        metadata={
            "name": "registerRef",
            "type": "Element",
        },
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
