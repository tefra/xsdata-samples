from pathlib import Path

import pytest
from lxml import etree

from bpmn.models import Definitions
from conftest import get_tags

cwd = Path(__file__).parent.absolute()
samples = sorted(cwd.glob("samples/*.bpmn"))
validator = etree.XMLSchema(etree.parse(cwd.joinpath("schemas/BPMN20.xsd")))


@pytest.mark.parametrize("sample", samples, ids=lambda path: path.stem)
def test_samples(sample, xml_parser, xml_serializer):
    ns_map: dict = {}
    obj = xml_parser.from_path(sample, Definitions, ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    expected = cwd.joinpath("output", sample.name)
    if expected.exists():
        assert expected.read_text() == result
    else:
        expected.parent.mkdir(exist_ok=True)
        expected.write_text(result)

    root = etree.fromstring(result.encode())
    validator.assertValid(root)
    assert get_tags(root) == get_tags(etree.parse(sample).getroot())


def test_waypoint_example(xml_parser, xml_serializer):
    fixture = "example"
    xml_fixture = cwd.joinpath(f"{fixture}.xml")
    xsdata_fixture = cwd.joinpath(f"{fixture}.xsdata.xml")
    ns_map: dict = {}
    obj = xml_parser.from_path(xml_fixture, Definitions, ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    if xsdata_fixture.exists():
        expected = xsdata_fixture.read_text()
        assert expected == result
    else:
        xsdata_fixture.write_text(result)
