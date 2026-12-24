from pathlib import Path

import pytest
from lxml import etree

from cda.models import ClinicalDocument

here = Path(__file__).parent
core = here / "CDA-core-2.0"
schema = etree.XMLSchema(
    etree.parse(core / "schema/extensions/SDTC/infrastructure/cda/CDA_SDTC.xsd")
)


def load_samples():
    paths = [*core.glob("examples/*.xml"), *here.glob("C-CDA-Examples/**/*.xml")]
    for path in sorted(paths):
        source = path.read_bytes()
        if b"<ClinicalDocument" not in source:
            continue

        marks = []
        try:
            if not schema.validate(etree.fromstring(source)):
                marks.append(pytest.mark.skip(reason="Sample is invalid"))
        except etree.XMLSyntaxError:
            marks.append(pytest.mark.skip(reason="Sample is not well-formed"))

        yield pytest.param(path, id=path.stem, marks=marks)


@pytest.mark.parametrize("sample", list(load_samples()))
def test_bindings(sample, xml_parser, xml_serializer):
    ns_map: dict = {}
    obj = xml_parser.from_path(sample, ClinicalDocument, ns_map=ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    output = here / "output" / sample.relative_to(here)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result)

    root = etree.fromstring(result.encode())
    schema.assertValid(root)

    source = etree.parse(sample).getroot()
    assert [e.tag for e in root.iter("*")] == [e.tag for e in source.iter("*")]
