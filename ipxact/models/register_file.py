from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ipxact.models.access_policies import AccessPolicies
from ipxact.models.alternate_registers import AlternateRegisters
from ipxact.models.array import Array
from ipxact.models.description import Description
from ipxact.models.display_name import DisplayName
from ipxact.models.field_type import FieldType
from ipxact.models.parameters import Parameters
from ipxact.models.short_description import ShortDescription
from ipxact.models.simple_access_handle import SimpleAccessHandle
from ipxact.models.unsigned_longint_expression import UnsignedLongintExpression
from ipxact.models.unsigned_positive_int_expression import (
    UnsignedPositiveIntExpression,
)
from ipxact.models.unsigned_positive_longint_expression import (
    UnsignedPositiveLongintExpression,
)
from ipxact.models.vendor_extensions import VendorExtensions
from ipxact.models.volatile import Volatile

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class RegisterFile:
    """
    A structure of registers and register files.

    :ivar name: Unique name
    :ivar display_name:
    :ivar short_description:
    :ivar description:
    :ivar access_handles:
    :ivar array:
    :ivar address_offset: Offset from the address block's baseAddress or
        the containing register file's addressOffset, expressed as the
        number of addressUnitBits from the containing memoryMap or
        localMemoryMap.
    :ivar choice:
    :ivar parameters:
    :ivar vendor_extensions:
    :ivar id:
    """

    class Meta:
        name = "registerFile"
        namespace = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"

    name: str = field(
        metadata={
            "type": "Element",
        }
    )
    display_name: DisplayName | None = field(
        default=None,
        metadata={
            "name": "displayName",
            "type": "Element",
        },
    )
    short_description: ShortDescription | None = field(
        default=None,
        metadata={
            "name": "shortDescription",
            "type": "Element",
        },
    )
    description: Description | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    access_handles: RegisterFile.AccessHandles | None = field(
        default=None,
        metadata={
            "name": "accessHandles",
            "type": "Element",
        },
    )
    array: Array | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    address_offset: UnsignedLongintExpression = field(
        metadata={
            "name": "addressOffset",
            "type": "Element",
        }
    )
    choice: list[
        RegisterFile.RegisterFileDefinitionRef
        | str
        | UnsignedPositiveLongintExpression
        | AccessPolicies
        | RegisterFile.Register
        | RegisterFile
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "registerFileDefinitionRef",
                    "type": ForwardRef(
                        "RegisterFile.RegisterFileDefinitionRef"
                    ),
                },
                {
                    "name": "typeIdentifier",
                    "type": str,
                },
                {
                    "name": "range",
                    "type": UnsignedPositiveLongintExpression,
                },
                {
                    "name": "accessPolicies",
                    "type": AccessPolicies,
                },
                {
                    "name": "register",
                    "type": ForwardRef("RegisterFile.Register"),
                },
                {
                    "name": "registerFile",
                    "type": ForwardRef("RegisterFile"),
                },
            ),
            "min_occurs": 1,
        },
    )
    parameters: Parameters | None = field(
        default=None,
        metadata={
            "type": "Element",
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

    @dataclass(kw_only=True)
    class AccessHandles:
        access_handle: list[SimpleAccessHandle] = field(
            default_factory=list,
            metadata={
                "name": "accessHandle",
                "type": "Element",
                "min_occurs": 1,
            },
        )

    @dataclass(kw_only=True)
    class RegisterFileDefinitionRef:
        value: str = field()
        type_definitions: str = field(
            metadata={
                "name": "typeDefinitions",
                "type": "Attribute",
            }
        )

    @dataclass(kw_only=True)
    class Register:
        """
        :ivar name: Unique name
        :ivar display_name:
        :ivar short_description:
        :ivar description:
        :ivar access_handles:
        :ivar array:
        :ivar address_offset: Offset from the address block's
            baseAddress or the containing register file's addressOffset,
            expressed as the number of addressUnitBits from the
            containing memoryMap or localMemoryMap.
        :ivar choice:
        :ivar alternate_registers:
        :ivar parameters:
        :ivar vendor_extensions:
        :ivar id:
        """

        name: str = field(
            metadata={
                "type": "Element",
            }
        )
        display_name: DisplayName | None = field(
            default=None,
            metadata={
                "name": "displayName",
                "type": "Element",
            },
        )
        short_description: ShortDescription | None = field(
            default=None,
            metadata={
                "name": "shortDescription",
                "type": "Element",
            },
        )
        description: Description | None = field(
            default=None,
            metadata={
                "type": "Element",
            },
        )
        access_handles: RegisterFile.Register.AccessHandles | None = field(
            default=None,
            metadata={
                "name": "accessHandles",
                "type": "Element",
            },
        )
        array: Array | None = field(
            default=None,
            metadata={
                "type": "Element",
            },
        )
        address_offset: UnsignedLongintExpression = field(
            metadata={
                "name": "addressOffset",
                "type": "Element",
            }
        )
        choice: list[
            RegisterFile.Register.RegisterDefinitionRef
            | str
            | UnsignedPositiveIntExpression
            | Volatile
            | AccessPolicies
            | FieldType
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "registerDefinitionRef",
                        "type": ForwardRef(
                            "RegisterFile.Register.RegisterDefinitionRef"
                        ),
                    },
                    {
                        "name": "typeIdentifier",
                        "type": str,
                    },
                    {
                        "name": "size",
                        "type": UnsignedPositiveIntExpression,
                    },
                    {
                        "name": "volatile",
                        "type": Volatile,
                    },
                    {
                        "name": "accessPolicies",
                        "type": AccessPolicies,
                    },
                    {
                        "name": "field",
                        "type": FieldType,
                    },
                ),
                "min_occurs": 1,
            },
        )
        alternate_registers: AlternateRegisters | None = field(
            default=None,
            metadata={
                "name": "alternateRegisters",
                "type": "Element",
            },
        )
        parameters: Parameters | None = field(
            default=None,
            metadata={
                "type": "Element",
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

        @dataclass(kw_only=True)
        class AccessHandles:
            access_handle: list[SimpleAccessHandle] = field(
                default_factory=list,
                metadata={
                    "name": "accessHandle",
                    "type": "Element",
                    "min_occurs": 1,
                },
            )

        @dataclass(kw_only=True)
        class RegisterDefinitionRef:
            value: str = field()
            type_definitions: str = field(
                metadata={
                    "name": "typeDefinitions",
                    "type": "Attribute",
                }
            )
