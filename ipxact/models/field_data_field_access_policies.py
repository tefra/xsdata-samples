from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.access import Access
from ipxact.models.access_restrictions import AccessRestrictions
from ipxact.models.address_block_ref import AddressBlockRef
from ipxact.models.alternate_register_ref import AlternateRegisterRef
from ipxact.models.bank_ref import BankRef
from ipxact.models.field_access_policy_definition_ref import (
    FieldAccessPolicyDefinitionRef,
)
from ipxact.models.field_access_properties_type import (
    FieldAccessPropertiesType,
)
from ipxact.models.field_ref import FieldRef
from ipxact.models.field_reference_group_address_space_ref import (
    FieldReferenceGroupAddressSpaceRef,
)
from ipxact.models.field_reference_group_memory_map_ref import (
    FieldReferenceGroupMemoryMapRef,
)
from ipxact.models.memory_remap_ref import MemoryRemapRef
from ipxact.models.mode_ref import ModeRef
from ipxact.models.modified_write_value import ModifiedWriteValue
from ipxact.models.read_action import ReadAction
from ipxact.models.read_response import ReadResponse
from ipxact.models.register_file_ref import RegisterFileRef
from ipxact.models.register_ref import RegisterRef
from ipxact.models.testable_test_constraint import TestableTestConstraint
from ipxact.models.unsigned_bit_expression import UnsignedBitExpression
from ipxact.models.vendor_extensions import VendorExtensions
from ipxact.models.write_value_constraint import WriteValueConstraint

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class FieldDataFieldAccessPolicies(FieldAccessPropertiesType):
    class Meta:
        global_type = False

    field_access_policy: list[
        FieldDataFieldAccessPolicies.FieldAccessPolicy
    ] = field(
        default_factory=list,
        metadata={
            "name": "fieldAccessPolicy",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class FieldAccessPolicy:
        """
        :ivar mode_ref:
        :ivar choice:
        :ivar broadcasts:
        :ivar access_restrictions: Access restrictions
        :ivar testable: Can the field be tested with an automated
            register test routine. The presumed value is true if not
            specified.
        :ivar reserved: Indicates that the field should be documented as
            reserved. The presumed value is '0' if not present.
        :ivar vendor_extensions:
        :ivar id:
        """

        mode_ref: list[ModeRef] = field(
            default_factory=list,
            metadata={
                "name": "modeRef",
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            },
        )
        choice: list[
            FieldAccessPolicyDefinitionRef
            | Access
            | ModifiedWriteValue
            | WriteValueConstraint
            | ReadAction
            | ReadResponse
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "fieldAccessPolicyDefinitionRef",
                        "type": FieldAccessPolicyDefinitionRef,
                        "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                    },
                    {
                        "name": "access",
                        "type": Access,
                        "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                    },
                    {
                        "name": "modifiedWriteValue",
                        "type": ModifiedWriteValue,
                        "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                    },
                    {
                        "name": "writeValueConstraint",
                        "type": WriteValueConstraint,
                        "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                    },
                    {
                        "name": "readAction",
                        "type": ReadAction,
                        "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                    },
                    {
                        "name": "readResponse",
                        "type": ReadResponse,
                        "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                    },
                ),
                "max_occurs": 5,
            },
        )
        broadcasts: (
            FieldDataFieldAccessPolicies.FieldAccessPolicy.Broadcasts | None
        ) = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            },
        )
        access_restrictions: AccessRestrictions | None = field(
            default=None,
            metadata={
                "name": "accessRestrictions",
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            },
        )
        testable: (
            FieldDataFieldAccessPolicies.FieldAccessPolicy.Testable | None
        ) = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            },
        )
        reserved: UnsignedBitExpression | None = field(
            default=None,
            metadata={
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                "empty_value": "0",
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

        @dataclass(kw_only=True)
        class Broadcasts:
            broadcast_to: list[
                FieldDataFieldAccessPolicies.FieldAccessPolicy.Broadcasts.BroadcastTo
            ] = field(
                default_factory=list,
                metadata={
                    "name": "broadcastTo",
                    "type": "Element",
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                    "min_occurs": 1,
                },
            )

            @dataclass(kw_only=True)
            class BroadcastTo:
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
                id: str | None = field(
                    default=None,
                    metadata={
                        "type": "Attribute",
                        "namespace": "http://www.w3.org/XML/1998/namespace",
                        "id": True,
                    },
                )

        @dataclass(kw_only=True)
        class Testable:
            """
            :ivar value:
            :ivar test_constraint: Constraint for an automated register
                test routine. 'unconstrained' (default) means may read
                and write all legal values. 'restore' means may read and
                write legal values but the value must be restored to the
                initially read value before accessing another register.
                'writeAsRead' has limitations on testability where only
                the value read before a write may be written to the
                field. 'readOnly' has limitations on testability where
                values may only be read from the field.
            """

            value: bool = field()
            test_constraint: TestableTestConstraint = field(
                default=TestableTestConstraint.UNCONSTRAINED,
                metadata={
                    "name": "testConstraint",
                    "type": "Attribute",
                },
            )
