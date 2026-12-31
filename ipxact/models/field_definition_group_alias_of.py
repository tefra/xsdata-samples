from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.address_block_ref import AddressBlockRef
from ipxact.models.alternate_register_ref import AlternateRegisterRef
from ipxact.models.bank_ref import BankRef
from ipxact.models.field_ref import FieldRef
from ipxact.models.field_reference_group_address_space_ref import (
    FieldReferenceGroupAddressSpaceRef,
)
from ipxact.models.field_reference_group_memory_map_ref import (
    FieldReferenceGroupMemoryMapRef,
)
from ipxact.models.memory_remap_ref import MemoryRemapRef
from ipxact.models.register_file_ref import RegisterFileRef
from ipxact.models.register_ref import RegisterRef

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class FieldDefinitionGroupAliasOf:
    class Meta:
        global_type = False

    address_space_ref_or_memory_map_ref_or_memory_remap_ref: list[
        FieldReferenceGroupAddressSpaceRef
        | FieldReferenceGroupMemoryMapRef
        | MemoryRemapRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "addressSpaceRef",
                    "type": FieldReferenceGroupAddressSpaceRef,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
                {
                    "name": "memoryMapRef",
                    "type": FieldReferenceGroupMemoryMapRef,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
                {
                    "name": "memoryRemapRef",
                    "type": MemoryRemapRef,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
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
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    address_block_ref: AddressBlockRef | None = field(
        default=None,
        metadata={
            "name": "addressBlockRef",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    register_file_ref: list[RegisterFileRef] = field(
        default_factory=list,
        metadata={
            "name": "registerFileRef",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    register_ref: RegisterRef | None = field(
        default=None,
        metadata={
            "name": "registerRef",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    alternate_register_ref: AlternateRegisterRef | None = field(
        default=None,
        metadata={
            "name": "alternateRegisterRef",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    field_ref: FieldRef = field(
        metadata={
            "name": "fieldRef",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        }
    )
