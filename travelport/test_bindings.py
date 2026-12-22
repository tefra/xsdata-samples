from pathlib import Path

import pytest
from lxml import etree

from travelport.models import (
    AirLowFareSearchPortTypeServiceInput,
    AirLowFareSearchPortTypeServiceOutput,
    LowFareSearchReq,
)

cwd = Path(__file__).parent.absolute()
xsd_location = str(cwd.joinpath("schemas/air_v52_0/AirReqRsp.xsd"))


def test_bindings(json_parser, xml_serializer):
    fixture = "low_fare_search"
    json_fixture = cwd.joinpath(f"{fixture}.json")
    xml_fixture = cwd.joinpath(f"{fixture}.xml")

    obj = json_parser.from_path(json_fixture, LowFareSearchReq)
    json_parser.context.reset()

    xml = xml_serializer.render(
        obj=obj,
        ns_map={
            None: "http://www.travelport.com/schema/air_v52_0",
            "ns1": "http://www.travelport.com/schema/common_v52_0",
        },
    )

    xml_fixture.write_text(xml)

    schema = etree.XMLSchema(etree.parse(xsd_location))
    is_valid = schema.validate(etree.parse(str(xml_fixture)))
    assert is_valid, schema.error_log


@pytest.mark.parametrize(
    ("fixture", "clazz", "payloads"),
    [
        (
            "low_fare_search_request",
            AirLowFareSearchPortTypeServiceInput,
            {
                "SessionContext": "SessionContext_v1/SessionContext_v1.xsd",
                "LowFareSearchReq": "air_v52_0/AirReqRsp.xsd",
            },
        ),
        (
            "low_fare_search_fault",
            AirLowFareSearchPortTypeServiceOutput,
            {"ErrorInfo": "common_v52_0/CommonReqRsp.xsd"},
        ),
    ],
)
def test_soap_bindings(xml_parser, xml_serializer, fixture, clazz, payloads):
    sample = cwd.joinpath(f"{fixture}.xml")
    output = cwd.joinpath(f"{fixture}.xsdata.xml")

    obj = xml_parser.from_path(sample, clazz)
    output.write_text(xml_serializer.render(obj))

    assert canonicalize(output) == canonicalize(sample)

    tree = etree.parse(str(output))
    for name, location in payloads.items():
        schema = etree.XMLSchema(etree.parse(str(cwd / "schemas" / location)))
        assert schema.validate(tree.find(f".//{{*}}{name}")), schema.error_log


def canonicalize(path):
    return etree.canonicalize(
        from_file=path,
        strip_text=True,
        rewrite_prefixes=True,
        qname_aware_tags=["faultcode"],
    )
