from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.description import Description
from ipxact.models.display_name import DisplayName
from ipxact.models.enumerated_values import EnumeratedValues
from ipxact.models.field_data_field_access_policies import (
    FieldDataFieldAccessPolicies,
)
from ipxact.models.reset import Reset
from ipxact.models.short_description import ShortDescription
from ipxact.models.unsigned_positive_int_expression import (
    UnsignedPositiveIntExpression,
)
from ipxact.models.vendor_extensions import VendorExtensions

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class FieldDefinitions:
    class Meta:
        name = "fieldDefinitions"
        namespace = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"

    field_definition: list[FieldDefinitions.FieldDefinition] = field(
        default_factory=list,
        metadata={
            "name": "fieldDefinition",
            "type": "Element",
            "min_occurs": 1,
        },
    )

    @dataclass(kw_only=True)
    class FieldDefinition:
        """
        :ivar name: Unique name
        :ivar display_name:
        :ivar short_description:
        :ivar description:
        :ivar type_identifier: Identifier name used to indicate that
            multiple field elements contain the exact same information
            for the elements in the fieldDefinitionGroup.
        :ivar bit_width: Width of the field in bits.
        :ivar volatile: Indicates whether the data is volatile. The
            presumed value is 'false' if not present.
        :ivar resets:
        :ivar field_access_policies:
        :ivar enumerated_values:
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
        type_identifier: str | None = field(
            default=None,
            metadata={
                "name": "typeIdentifier",
                "type": "Element",
            },
        )
        bit_width: UnsignedPositiveIntExpression = field(
            metadata={
                "name": "bitWidth",
                "type": "Element",
            }
        )
        volatile: bool | None = field(
            default=None,
            metadata={
                "type": "Element",
                "empty_value": "false",
            },
        )
        resets: FieldDefinitions.FieldDefinition.Resets | None = field(
            default=None,
            metadata={
                "type": "Element",
            },
        )
        field_access_policies: FieldDataFieldAccessPolicies | None = field(
            default=None,
            metadata={
                "name": "fieldAccessPolicies",
                "type": "Element",
            },
        )
        enumerated_values: EnumeratedValues | None = field(
            default=None,
            metadata={
                "name": "enumeratedValues",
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
        class Resets:
            """
            :ivar reset: BitField reset value
            """

            reset: list[Reset] = field(
                default_factory=list,
                metadata={
                    "type": "Element",
                    "min_occurs": 1,
                },
            )
