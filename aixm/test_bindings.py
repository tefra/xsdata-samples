from pathlib import Path

import pytest
from lxml import etree

from aixm.models import AixmbasicMessage

here = Path(__file__).parent
schemas = here / "schemas"
samples = sorted(
    str(p.relative_to(here / "samples")) for p in here.glob("samples/**/*.xml")
)
XSI_NIL = "{http://www.w3.org/2001/XMLSchema-instance}nil"


class LocalResolver(etree.Resolver):
    def resolve(self, system_url, public_id, context):
        path = schemas / system_url.removeprefix("http://")
        if system_url.startswith("http://") and path.exists():
            return self.resolve_filename(str(path), context)
        return None


def load_schema():
    parser = etree.XMLParser()
    parser.resolvers.add(LocalResolver())
    path = schemas / "www.aixm.aero/schema/5.1.1/message/AIXM_BasicMessage.xsd"
    return etree.XMLSchema(etree.parse(path, parser))


schema = load_schema()


def get_tags(root):
    return [e.tag for e in root.iter(etree.Element) if e.get(XSI_NIL) != "true"]


@pytest.mark.parametrize("sample", samples)
def test_bindings(sample, xml_parser, xml_serializer):
    path = here / "samples" / sample
    ns_map: dict = {}
    obj = xml_parser.from_path(path, AixmbasicMessage, ns_map=ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    output = here / "output" / sample
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result)

    root = etree.fromstring(result.encode())
    schema.assertValid(root)
    assert get_tags(root) == get_tags(etree.parse(path).getroot())
