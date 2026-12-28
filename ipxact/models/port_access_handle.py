from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.port_slice_type import PortSliceType
from ipxact.models.unsigned_int_expression import UnsignedIntExpression
from ipxact.models.vendor_extensions import VendorExtensions

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class PortAccessHandle:
    """
    :ivar view_ref: A list of views this accessHandle is applicable to.
        Note this element is optional, if it is not present the
        accessHandle applies to all views.
    :ivar indices: For a multi dimensional IP-XACT object, indices can
        be specified to select the element the accessHandle applies to.
        This is an index into a multi-dimensional array and follows
        C-semantics for indexing.
    :ivar slices:
    :ivar vendor_extensions:
    :ivar force:
    :ivar id:
    """

    class Meta:
        name = "portAccessHandle"

    view_ref: list[PortAccessHandle.ViewRef] = field(
        default_factory=list,
        metadata={
            "name": "viewRef",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    indices: PortAccessHandle.Indices | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
        },
    )
    slices: list[PortSliceType] = field(
        default_factory=list,
        metadata={
            "wrapper": "slices",
            "name": "slice",
            "type": "Element",
            "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
            "min_occurs": 1,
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
    force: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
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
    class ViewRef:
        value: str = field()
        id: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.w3.org/XML/1998/namespace",
                "id": True,
            },
        )

    @dataclass(kw_only=True)
    class Indices:
        """
        :ivar index: An index into the IP-XACT object.
        """

        index: list[PortAccessHandle.Indices.Index] = field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                "min_occurs": 1,
            },
        )

        @dataclass(kw_only=True)
        class Index(UnsignedIntExpression):
            id: str | None = field(
                default=None,
                metadata={
                    "type": "Attribute",
                    "namespace": "http://www.w3.org/XML/1998/namespace",
                    "id": True,
                },
            )
