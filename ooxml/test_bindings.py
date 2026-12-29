from pathlib import Path
from zipfile import ZipFile, is_zipfile

import pytest
from lxml import etree
from xsdata.models.enums import Namespace

import ooxml.models  # noqa: F401
from conftest import get_tags

here = Path(__file__).parent
samples = (
    here / "Open-XML-SDK/test/DocumentFormat.OpenXml.Tests.Assets/assets/TestFiles"
)


def load_schemas():
    # The schemas import the xml namespace without a location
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

    return set(locations), etree.XMLSchema(root)


namespaces, schema = load_schemas()


def load_samples():
    for path in sorted(filter(is_zipfile, samples.iterdir())):
        with ZipFile(path) as document:
            for name in sorted(document.namelist()):
                if not name.endswith(".xml"):
                    continue

                content = document.read(name)
                root = etree.fromstring(content)
                if etree.QName(root).namespace not in namespaces:
                    continue

                marks = []
                if not schema.validate(root):
                    marks.append(pytest.mark.skip(reason="Part is invalid"))

                part = f"{path.name}/{name}"
                yield pytest.param(part, content, id=part, marks=marks)


@pytest.mark.parametrize("part,content", list(load_samples()))
def test_bindings(part, content, xml_parser, xml_serializer, code_serializer):
    ns_map: dict = {}
    obj = xml_parser.from_bytes(content, ns_map=ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    output = here / "output" / part
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result)
    output.with_suffix(".py").write_text(code_serializer.render(obj))

    root = etree.fromstring(result.encode())
    schema.assertValid(root)

    expected = get_tags(etree.fromstring(content))
    actual = get_tags(root)
    if etree.QName(root).localname == "Properties":
        # The schema allows the properties in any order
        expected.sort()
        actual.sort()

    assert actual == expected
