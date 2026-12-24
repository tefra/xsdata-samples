from pathlib import Path

import pytest
from lxml import etree

from datexii.models import Payload

here = Path(__file__).parent
output = here.joinpath("output")
samples = sorted(here.glob("samples/*.xml"))
validator = etree.XMLSchema(
    etree.parse(here.joinpath("schemas/DATEXII_3_D2Payload.xsd"))
)


@pytest.mark.parametrize("sample", samples, ids=lambda path: path.stem)
def test_bindings(sample, xml_parser, xml_serializer, code_serializer):
    ns_map: dict = {}
    obj = xml_parser.from_path(sample, Payload, ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)
    code = code_serializer.render(obj)

    expected = output.joinpath(sample.name)
    expected.parent.mkdir(parents=True, exist_ok=True)
    expected.with_suffix(".py").write_text(code)

    if expected.exists():
        assert expected.read_text() == result
    else:
        expected.write_text(result)

    validator.assertValid(etree.fromstring(result.encode()))
