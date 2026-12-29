from pathlib import Path

import pytest
import xmlschema
from lxml import etree

from conftest import get_tags
from mathml.models.org.w3.pkg_1998.math.math_ml import Math

here = Path(__file__).parent
repo = here / "mathml-schema"
# lxml rejects the content model of apply
schema = xmlschema.XMLSchema10(repo / "mathml3/xsd/mathml3.xsd")


def load_samples():
    for path in sorted(repo.glob("mathml4/test/test-*.xml")):
        try:
            valid = schema.is_valid(etree.parse(path))
        except etree.XMLSyntaxError:
            valid = False

        marks = [] if valid else [pytest.mark.skip(reason="Not valid for MathML 3")]
        yield pytest.param(path, id=path.stem, marks=marks)


@pytest.mark.parametrize("sample", list(load_samples()))
def test_bindings(sample, xml_parser, xml_serializer, code_serializer):
    ns_map: dict = {}
    obj = xml_parser.from_path(sample, Math, ns_map=ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    output = here / "output" / sample.name
    output.parent.mkdir(exist_ok=True)
    output.write_text(result)
    output.with_suffix(".py").write_text(code_serializer.render(obj))

    schema.validate(result)
    root = etree.fromstring(result.encode())
    assert get_tags(root) == get_tags(etree.parse(sample).getroot())
