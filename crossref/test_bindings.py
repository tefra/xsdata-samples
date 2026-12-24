from pathlib import Path

import pytest

from crossref.models.org.crossref.schema.pkg_5.pkg_5 import DoiBatch

here = Path(__file__).parent
examples = sorted(here.glob("schema/best-practice-examples/*5.5.0*.xml"))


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
