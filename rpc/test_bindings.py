from pathlib import Path

import pytest
from lxml import etree

from rpc import models

here = Path(__file__).parent


def canonicalize(path: Path) -> str:
    return etree.canonicalize(
        from_file=path,
        strip_text=True,
        rewrite_prefixes=True,
        qname_aware_tags=["faultcode"],
    )


@pytest.mark.parametrize(
    ("sample", "clazz"),
    [
        ("orders_place_order_input", models.OrdersPlaceOrderInput),
        ("orders_place_order_output", models.OrdersPlaceOrderOutput),
        ("orders_place_order_fault", models.OrdersPlaceOrderOutput),
        ("orders_cancel_order_input", models.OrdersCancelOrderInput),
        ("stock_place_order_input", models.WarehousePlaceOrderInput),
        ("stock_place_order_output", models.WarehousePlaceOrderOutput),
    ],
)
def test_bindings(xml_parser, xml_serializer, sample, clazz):
    path = here / "samples" / f"{sample}.xml"
    output = here / "output" / f"{sample}.xml"

    obj = xml_parser.from_path(path, clazz)
    output.parent.mkdir(exist_ok=True)
    output.write_text(xml_serializer.render(obj))

    assert canonicalize(output) == canonicalize(path)
