from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from xsdata.models.datatype import XmlDate

__NAMESPACE__ = "urn:stock"


@dataclass(kw_only=True)
class PlaceOrder:
    class Meta:
        namespace = "urn:stock"

    sku: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    urgent: bool = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class PlaceOrderResponse:
    class Meta:
        name = "placeOrderResponse"
        namespace = "urn:stock"

    arrival: XmlDate = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class WarehousePlaceOrderInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: WarehousePlaceOrderInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: WarehousePlaceOrderInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        place_order: PlaceOrder = field(
            metadata={
                "name": "placeOrder",
                "type": "Element",
                "namespace": "urn:stock",
            }
        )

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )


@dataclass(kw_only=True)
class WarehousePlaceOrderOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: WarehousePlaceOrderOutput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: WarehousePlaceOrderOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        place_order_response: PlaceOrderResponse | None = field(
            default=None,
            metadata={
                "name": "placeOrderResponse",
                "type": "Element",
                "namespace": "urn:stock",
            },
        )
        fault: WarehousePlaceOrderOutput.Body.Fault | None = field(
            default=None,
            metadata={
                "name": "Fault",
                "type": "Element",
            },
        )

        @dataclass(kw_only=True)
        class Fault:
            faultcode: QName = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultstring: str = field(
                metadata={
                    "type": "Element",
                    "namespace": "",
                }
            )
            faultactor: str | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )
            detail: object | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )

    @dataclass(kw_only=True)
    class Header:
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )


class WarehousePlaceOrder:
    style = "rpc"
    location = "http://localhost/stock"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:stock#placeOrder"
    input = WarehousePlaceOrderInput
    output = WarehousePlaceOrderOutput
