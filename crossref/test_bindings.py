from pathlib import Path

import pytest
import xmlschema
from lxml import etree

from conftest import get_tags
from crossref.models.org.crossref.schema.pkg_5_5_0 import DoiBatch

here = Path(__file__).parent
examples = sorted(here.glob("schema/best-practice-examples/*5.5.0*.xml"))
schemas = here.joinpath("schema/schemas")
mathml = schemas.joinpath("standard-modules/mathml3/mathml3.xsd")
validator = xmlschema.XMLSchema11(
    schemas.joinpath("crossref5.5.0.xsd"),
    allow="local",
    uri_mapper={
        "http://www.w3.org/Math/XMLSchema/mathml3/mathml3.xsd": mathml.as_uri()
    },
)


@pytest.mark.parametrize("example", examples, ids=lambda path: path.name)
def test_bindings(example, xml_parser, xml_serializer):
    obj = xml_parser.from_path(example, DoiBatch)

    ns_map = {
        None: "http://www.crossref.org/schema/5.5.0",
        "ai": "http://www.crossref.org/AccessIndicators.xsd",
        "fr": "http://www.crossref.org/fundref.xsd",
    }
    result = xml_serializer.render(obj, ns_map=ns_map)

    output = here.joinpath("output").joinpath(example.name)
    if output.exists():
        assert output.read_text() == result
    else:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(result)

    validator.validate(result)

    source = etree.parse(example)
    etree.strip_elements(
        source, "{http://www.ncbi.nlm.nih.gov/JATS1}*", with_tail=False
    )
    root = etree.fromstring(result.encode())
    assert sorted(get_tags(root)) == sorted(get_tags(source.getroot()))
