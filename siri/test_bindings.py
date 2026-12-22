from pathlib import Path

import pytest
from lxml import etree

from siri import models

here = Path(__file__).parent
examples = here / "SIRI/examples"
samples = sorted(str(path.relative_to(examples)) for path in examples.rglob("*.xml"))
validator = etree.XMLSchema(etree.parse(str(here / "SIRI/xsd/siri.xsd")))


@pytest.mark.parametrize("sample", samples)
def test_bindings(sample, xml_parser, xml_serializer):
    source = etree.parse(str(examples / sample))
    clazz = getattr(models, etree.QName(source.getroot()).localname)

    ns_map: dict = {}
    obj = xml_parser.from_path(examples / sample, clazz, ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    output = here / "output" / sample
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result)

    validator.assertValid(etree.fromstring(result.encode()))
