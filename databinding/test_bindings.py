from pathlib import Path

import pytest
from lxml import etree

from databinding.models import examples

here = Path(__file__).parent
output_dir = here.joinpath("output")

EX = "{http://www.w3.org/2002/ws/databinding/examples/6/09/}"
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"

known_failures = {
    "NillableOptionalElement01": "Absent nillable element is written as xsi:nil",
    "NullEnumerationType01": "Empty string enumeration value is not parsed",
}


def load_schema():
    wsdl = etree.parse(here.joinpath("schemas/examples.wsdl"))
    schema = wsdl.find(".//{http://www.w3.org/2001/XMLSchema}schema")
    return etree.XMLSchema(etree.fromstring(etree.tostring(schema, with_tail=False)))


def load_input_types():
    services = [v for v in vars(examples).values() if hasattr(v, "soap_action")]
    return {s.soap_action.rpartition("#")[2]: s.input for s in services}


def load_messages():
    root = etree.parse(here.joinpath("samples/examples-soap11.xml")).getroot()
    for message in root.iterchildren(f"{EX}message"):
        name = message.get(XML_ID)
        envelope = etree.fromstring(etree.tostring(message.find("{*}Envelope")))
        operation = envelope.find("{*}Body")[0]
        operation_name = etree.QName(operation).localname
        # The combined file omits the namespace of most operation elements
        operation.tag = f"{EX}{operation_name}"
        # xsdata rejects headers that the wsdl doesn't declare, even empty ones
        envelope.remove(envelope.find("{*}Header"))

        marks = []
        if operation_name not in input_types:
            marks.append(pytest.mark.skip(reason="Example is excluded from the wsdl"))
        elif not schema.validate(operation):
            marks.append(pytest.mark.skip(reason="Sample is invalid"))
        elif name in known_failures:
            marks.append(pytest.mark.xfail(reason=known_failures[name], strict=True))

        input_type = input_types.get(operation_name)
        yield pytest.param(name, envelope, input_type, id=name, marks=marks)


schema = load_schema()
input_types = load_input_types()


@pytest.mark.parametrize("name,envelope,input_type", list(load_messages()))
def test_bindings(name, envelope, input_type, xml_parser, xml_serializer):
    ns_map: dict = {}
    obj = xml_parser.from_bytes(etree.tostring(envelope), input_type, ns_map=ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    root = etree.fromstring(result.encode())
    schema.assertValid(root.find("{*}Body")[0])
    assert sorted(e.tag for e in envelope.iter()) == sorted(e.tag for e in root.iter())

    expected = output_dir.joinpath(f"{name}.xml")
    if expected.exists():
        assert expected.read_text().strip() == result.strip()
    else:
        expected.parent.mkdir(parents=True, exist_ok=True)
        expected.write_text(result + "\n")
