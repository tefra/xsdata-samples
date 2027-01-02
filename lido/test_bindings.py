from pathlib import Path

import pytest
from lxml import etree

from conftest import get_tags
from lido import models

here = Path(__file__).parent
samples = sorted(path.name for path in here.glob("samples/*.xml"))


class LocalResolver(etree.Resolver):
    def resolve(self, system_url, public_id, context):
        path = here / "schemas" / system_url.removeprefix("http://")
        if path.exists():
            return self.resolve_filename(str(path), context)
        return None


parser = etree.XMLParser()
parser.resolvers.add(LocalResolver())
schema = etree.XMLSchema(
    etree.parse(here / "schemas/lido-schema.org/schema/v1.1/lido-v1.1.xsd", parser)
)


@pytest.mark.parametrize("sample", samples)
def test_bindings(sample, xml_parser, xml_serializer):
    source = etree.parse(here / "samples" / sample).getroot()
    clazz = models.Lido if etree.QName(source).localname == "lido" else models.LidoWrap

    ns_map: dict = {}
    obj = xml_parser.from_path(here / "samples" / sample, clazz, ns_map=ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    output = here / "output" / sample
    if output.exists():
        assert output.read_text() == result
    else:
        output.parent.mkdir(exist_ok=True)
        output.write_text(result)

    root = etree.fromstring(result.encode())
    schema.assertValid(root)
    assert get_tags(root) == get_tags(source)


def test_gml_is_excluded():
    assert not hasattr(models, "Point")
