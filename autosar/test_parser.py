from pathlib import Path

import pytest
from lxml import etree

from autosar.models import Autosar
from conftest import get_tags

cwd = Path(__file__).parent.absolute()
samples = sorted(cwd.glob("samples/*.arxml"))


@pytest.fixture(scope="module")
def validator():
    return etree.XMLSchema(
        etree.parse(cwd.joinpath("schemas/AUTOSAR_00055_COMPACT.xsd"))
    )


@pytest.mark.parametrize("sample", samples, ids=lambda path: path.stem)
def test_samples(sample, validator, xml_parser, xml_serializer):
    obj = xml_parser.from_path(sample, Autosar)
    result = xml_serializer.render(obj)

    expected = cwd.joinpath("output", sample.name)
    if expected.exists():
        assert expected.read_text() == result
    else:
        expected.parent.mkdir(exist_ok=True)
        expected.write_text(result)

    root = etree.fromstring(result.encode())
    validator.assertValid(root)
    assert get_tags(root) == get_tags(etree.parse(sample).getroot())


def test_ecu_example(xml_parser, xml_serializer):
    fixture = "MyECU.ecuc"
    xml_fixture = cwd.joinpath(f"{fixture}.arxml")
    xsdata_fixture = cwd.joinpath(f"{fixture}.xsdata.xml")

    obj = xml_parser.from_path(xml_fixture, Autosar)
    result = xml_serializer.render(obj)

    if xsdata_fixture.exists():
        expected = xsdata_fixture.read_text()
        assert expected == result
    else:
        xsdata_fixture.write_text(result)
