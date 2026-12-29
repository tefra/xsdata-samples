from pathlib import Path

import pytest
from lxml import etree
from xsdata.models.enums import Namespace

from conftest import get_tags
from spring.models.org.springframework.schema import Beans

here = Path(__file__).parent
samples = here / "samples"


def load_schema():
    # The schemas import each other and the xml namespace without a location
    locations = {Namespace.XML.uri: Namespace.XML.location}
    for path in sorted((here / "schemas").glob("*.xsd")):
        namespace = etree.parse(path).getroot().get("targetNamespace")
        locations[namespace] = path.as_uri()

    root = etree.Element("{http://www.w3.org/2001/XMLSchema}schema")
    for namespace, location in locations.items():
        etree.SubElement(
            root,
            "{http://www.w3.org/2001/XMLSchema}import",
            namespace=namespace,
            schemaLocation=location,
        )

    return etree.XMLSchema(root)


@pytest.fixture(scope="module")
def schema():
    return load_schema()


@pytest.mark.parametrize(
    "sample",
    sorted(samples.rglob("*.xml")),
    ids=lambda path: path.relative_to(samples).as_posix(),
)
def test_bindings(sample, schema, xml_parser, xml_serializer, code_serializer):
    ns_map: dict = {}
    obj = xml_parser.from_path(sample, Beans, ns_map=ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    output = here / "output" / sample.relative_to(samples)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result)
    output.with_suffix(".py").write_text(code_serializer.render(obj))

    root = etree.fromstring(result.encode())
    schema.assertValid(root)
    assert get_tags(root) == get_tags(etree.parse(sample).getroot())
