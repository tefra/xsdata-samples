import hashlib
from pathlib import Path

import pytest
from lxml import etree

from netex.models import PublicationDelivery

here = Path(__file__).parent
output = here.joinpath("output")
functions = here.joinpath("NeTEx/examples/functions")
samples = [str(sample.relative_to(functions)) for sample in functions.rglob("*.xml")]
schemas = here.joinpath("NeTEx/xsd")
checksum = output.joinpath("validated.sha256")


@pytest.mark.parametrize("sample", samples)
def test_bindings(sample, xml_parser, xml_serializer, code_serializer):
    ns_map: dict = {}
    obj = xml_parser.from_path(functions.joinpath(sample), PublicationDelivery, ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)
    code = code_serializer.render(obj)

    expected = output.joinpath(sample)
    expected.parent.mkdir(parents=True, exist_ok=True)
    expected.with_suffix(".py").write_text(code)

    if expected.exists():
        assert expected.read_text().strip() == result.strip()
    else:
        expected.write_text(result + "\n")


def test_outputs_are_valid():
    # Compiling the schema takes about 20 seconds, skip it when neither
    # the schemas nor the outputs changed since the last validation
    outputs = [output.joinpath(sample) for sample in samples]
    digest = hashlib.sha256()
    for path in sorted([*schemas.rglob("*.xsd"), *outputs]):
        digest.update(path.relative_to(here).as_posix().encode())
        digest.update(path.read_bytes())

    current = digest.hexdigest()
    if checksum.exists() and checksum.read_text().strip() == current:
        return

    validator = etree.XMLSchema(etree.parse(str(schemas / "NeTEx_publication.xsd")))
    for path in outputs:
        validator.assertValid(etree.parse(str(path)))

    checksum.write_text(current + "\n")
