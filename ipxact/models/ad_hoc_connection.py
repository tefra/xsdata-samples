from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ipxact.models.complex_tied_value_expression import (
    ComplexTiedValueExpression,
)
from ipxact.models.description import Description
from ipxact.models.display_name import DisplayName
from ipxact.models.external_port_reference import ExternalPortReference
from ipxact.models.part_select import PartSelect
from ipxact.models.short_description import ShortDescription
from ipxact.models.sub_port_reference import SubPortReference
from ipxact.models.vendor_extensions import VendorExtensions

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class AdHocConnection:
    """
    Represents an ad-hoc connection between component ports.

    :ivar name: Unique name
    :ivar display_name:
    :ivar short_description:
    :ivar description:
    :ivar tied_value: The logic value of this connection. The value can
        be an unsigned bit vector expression or the string values 'open'
        or 'default'. Only valid for ports of style wire.
    :ivar port_references: Liist of internal and external port
        references involved in the adhocConnection
    :ivar vendor_extensions:
    :ivar id:
    """

    class Meta:
        name = "adHocConnection"
        namespace = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"

    name: str = field(
        metadata={
            "type": "Element",
            "white_space": "collapse",
            "pattern": r"^(?:[^\x00-9;-@\[-\^`{-\xbf\xd7\xf7\u0300-\u036f\u037e\u2000-\u200b\u200e-\u206f\u2190-\u2bff\u2ff0-\u3000\ue000-\uf8ff\ufdd0-\ufdef\ufffe\uffff\U000f0000-\U0010ffff][\w.\-:]*)$",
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
    tied_value: ComplexTiedValueExpression | None = field(
        default=None,
        metadata={
            "name": "tiedValue",
            "type": "Element",
        },
    )
    port_references: AdHocConnection.PortReferences = field(
        metadata={
            "name": "portReferences",
            "type": "Element",
        }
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
    class PortReferences:
        internal_port_reference_or_external_port_reference: list[
            AdHocConnection.PortReferences.InternalPortReference
            | ExternalPortReference
        ] = field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "internalPortReference",
                        "type": ForwardRef(
                            "AdHocConnection.PortReferences.InternalPortReference"
                        ),
                    },
                    {
                        "name": "externalPortReference",
                        "type": ExternalPortReference,
                    },
                ),
                "min_occurs": 1,
            },
        )

        @dataclass(kw_only=True)
        class InternalPortReference:
            """
            :ivar sub_port_reference:
            :ivar part_select:
            :ivar vendor_extensions:
            :ivar port_ref: A port on the on the referenced component
                from componentInterfaceRef.
            :ivar component_instance_ref: A reference to the
                instanceName element of a component in this design.
            :ivar id:
            """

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
            vendor_extensions: VendorExtensions | None = field(
                default=None,
                metadata={
                    "name": "vendorExtensions",
                    "type": "Element",
                },
            )
            port_ref: str = field(
                metadata={
                    "name": "portRef",
                    "type": "Attribute",
                    "white_space": "collapse",
                    "pattern": r"^(?:[^\x00-9;-@\[-\^`{-\xbf\xd7\xf7\u0300-\u036f\u037e\u2000-\u200b\u200e-\u206f\u2190-\u2bff\u2ff0-\u3000\ue000-\uf8ff\ufdd0-\ufdef\ufffe\uffff\U000f0000-\U0010ffff][\w.\-:]*)$",
                }
            )
            component_instance_ref: str = field(
                metadata={
                    "name": "componentInstanceRef",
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
