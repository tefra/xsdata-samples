from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from rpc.models.interface import (
    CancelOrder,
    PlaceOrder,
    PlaceOrderResult,
)
from rpc.models.types import (
    OrderRejected,
    Session,
)

__NAMESPACE__ = "urn:orders"


@dataclass(kw_only=True)
class OrdersCancelOrderInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: OrdersCancelOrderInput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: OrdersCancelOrderInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        cancel_order: CancelOrder = field(
            metadata={
                "name": "cancelOrder",
                "type": "Element",
                "namespace": "urn:orders",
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
class OrdersPlaceOrderInput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: OrdersPlaceOrderInput.Header = field(
        metadata={
            "name": "Header",
            "type": "Element",
        }
    )
    body: OrdersPlaceOrderInput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Header:
        session: Session = field(
            metadata={
                "name": "Session",
                "type": "Element",
                "namespace": "urn:orders:types",
            }
        )
        any_element: list[object] = field(
            default_factory=list,
            metadata={
                "type": "Wildcard",
                "namespace": "##any",
            },
        )

    @dataclass(kw_only=True)
    class Body:
        place_order: PlaceOrder = field(
            metadata={
                "name": "placeOrder",
                "type": "Element",
                "namespace": "urn:orders",
            }
        )


@dataclass(kw_only=True)
class OrdersPlaceOrderOutput:
    class Meta:
        name = "Envelope"
        namespace = "http://schemas.xmlsoap.org/soap/envelope/"

    header: OrdersPlaceOrderOutput.Header | None = field(
        default=None,
        metadata={
            "name": "Header",
            "type": "Element",
        },
    )
    body: OrdersPlaceOrderOutput.Body = field(
        metadata={
            "name": "Body",
            "type": "Element",
        }
    )

    @dataclass(kw_only=True)
    class Body:
        place_order_response: PlaceOrderResult | None = field(
            default=None,
            metadata={
                "name": "placeOrderResponse",
                "type": "Element",
                "namespace": "urn:orders",
            },
        )
        fault: OrdersPlaceOrderOutput.Body.Fault | None = field(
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
            detail: OrdersPlaceOrderOutput.Body.Fault.Detail | None = field(
                default=None,
                metadata={
                    "type": "Element",
                    "namespace": "",
                },
            )

            @dataclass(kw_only=True)
            class Detail:
                order_rejected: OrderRejected | None = field(
                    default=None,
                    metadata={
                        "name": "OrderRejected",
                        "type": "Element",
                        "namespace": "urn:orders:types",
                    },
                )
                any_element: list[object] = field(
                    default_factory=list,
                    metadata={
                        "type": "Wildcard",
                        "namespace": "##any",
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


class OrdersCancelOrder:
    style = "rpc"
    location = "http://localhost/orders"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:orders#cancelOrder"
    input = OrdersCancelOrderInput


class OrdersPlaceOrder:
    style = "rpc"
    location = "http://localhost/orders"
    transport = "http://schemas.xmlsoap.org/soap/http"
    soap_action = "urn:orders#placeOrder"
    input = OrdersPlaceOrderInput
    output = OrdersPlaceOrderOutput
