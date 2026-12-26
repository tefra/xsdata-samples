from pathlib import Path

import pytest
from lxml import etree

from musicxml.models import ScorePartwise

here = Path(__file__).parent
samples_dir = here / "musicxmlTestSuite/xmlFiles"
dtd = etree.DTD(here / "musicxml/schema/partwise.dtd")
defaults = {
    (element.name, attribute.name, attribute.default_value)
    for element in dtd.iterelements()
    for attribute in element.iterattributes()
}


def load_samples():
    for path in sorted(samples_dir.glob("*.musicxml")):
        marks = []
        if not dtd.validate(etree.parse(path)):
            marks.append(pytest.mark.skip(reason="Sample is invalid"))

        yield pytest.param(path, id=path.stem, marks=marks)


def content(root):
    # The serializer leaves out the attributes with the default value of the DTD
    return [
        (
            element.tag,
            (element.text or "").strip(),
            {
                name: value
                for name, value in element.attrib.items()
                if (element.tag, name, value) not in defaults
            },
            element.getparent().tag if element.getparent() is not None else None,
        )
        for element in root.iter("*")
    ]


@pytest.mark.parametrize("sample", list(load_samples()))
def test_bindings(sample, xml_parser, xml_serializer):
    obj = xml_parser.from_path(sample, ScorePartwise)
    result = xml_serializer.render(obj)

    output = here / "output" / sample.name
    output.parent.mkdir(exist_ok=True)
    output.write_text(result)

    root = etree.fromstring(result.encode())
    dtd.assertValid(root)

    assert content(root) == content(etree.parse(sample).getroot())
