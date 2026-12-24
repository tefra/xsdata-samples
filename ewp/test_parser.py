import json
from pathlib import Path

import pytest
from xsdata.formats.dataclass.serializers import DictFactory

from ewp.models import Catalogue, Manifest  # noqa

cwd = Path(__file__).parent.absolute()


@pytest.mark.parametrize("fixture", ["catalogue-example", "manifest-example"])
def test_bindings(fixture, xml_parser, json_serializer):
    xml_fixture = cwd.joinpath(f"{fixture}.xml")
    json_fixture = cwd.joinpath(f"{fixture}.json")

    obj = xml_parser.from_path(xml_fixture)

    json_serializer.dict_factory = DictFactory.FILTER_NONE
    result = json_serializer.render(obj)

    if json_fixture.exists():
        expected = json_fixture.read_text()
        assert json.loads(expected) == json.loads(result)
    else:
        json_fixture.write_text(result + "\n")
