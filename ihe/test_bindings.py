from functools import cache
from pathlib import Path

import pytest
import xmlschema
from lxml import etree
from xsdata.formats.dataclass.context import XmlContext

from ihe import models

here = Path(__file__).parent
repo = here / "ITI-Info"
schemas = repo / "schema"
locations = {
    "urn:hl7-org:v3": "HL7V3/NE2008/multicacheschemas/{name}.xsd",
    "urn:ihe:iti:rmd:2017": "IHE/RMD.xsd",
    "urn:ihe:iti:xcpd:2009": "IHE/XCPD_PLQ.xsd",
    "urn:ihe:iti:xds-b:2007": "IHE/XDS.b_DocumentRepository.xsd",
    "urn:oasis:names:tc:ebxml-regrep:xsd:lcm:3.0": "ebRS/lcm.xsd",
    "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0": "ebRS/query.xsd",
    "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0": "ebRS/rs.xsd",
}


@cache
def load_schema(location):
    # lxml can't load the remote imports of ebRS, xmlschema the includes of HL7
    if location.startswith(("ebRS", "IHE/RMD", "IHE/XDS.b")):
        return xmlschema.XMLSchema(schemas / location, allow="local")

    return etree.XMLSchema(etree.parse(schemas / location))


def find_errors(payload):
    qname = etree.QName(payload)
    # The continue and cancel messages are declared in the same schema
    name = qname.localname.removesuffix("_Continue").removesuffix("_Cancel")
    schema = load_schema(locations[qname.namespace].format(name=name))
    if isinstance(schema, etree.XMLSchema):
        schema.validate(payload)
        return list(schema.error_log)

    return list(schema.iter_errors(payload))


def load_envelopes(context):
    services = [v for v in vars(models).values() if hasattr(v, "transport")]
    messages = [m for s in services for m in (s.input, s.output)]
    return {
        (m.Meta.namespace, var.local_name): m
        for m in messages
        for var in context.build(m.Body).get_element_vars()
    }


def get_payload(root):
    if etree.QName(root).localname != "Envelope":
        return root

    return next(root.find("{*}Body").iterchildren("*"), None)


def load_samples(context):
    envelopes = load_envelopes(context)
    for path in sorted(repo.glob("examples/**/*.xml")):
        try:
            root = etree.parse(path).getroot()
        except etree.XMLSyntaxError:
            continue

        payload = get_payload(root)
        if payload is None:
            continue

        if payload is root:
            clazz = context.find_type(payload.tag)
        else:
            name = etree.QName(payload).localname
            clazz = envelopes.get((etree.QName(root).namespace, name))

        if clazz is None:
            continue

        marks = []
        if find_errors(payload):
            marks.append(pytest.mark.skip(reason="Sample is invalid"))

        sample = path.relative_to(repo / "examples")
        yield pytest.param(path, clazz, id=str(sample), marks=marks)


def pytest_generate_tests(metafunc):
    context = XmlContext(class_type=metafunc.config.getoption("--output-format"))
    metafunc.parametrize(("sample", "clazz"), list(load_samples(context)))


def test_bindings(sample, clazz, xml_parser, xml_serializer):
    ns_map: dict = {}
    obj = xml_parser.from_path(sample, clazz, ns_map=ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    output = here / "output" / sample.relative_to(repo / "examples")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result)

    root = etree.fromstring(result.encode())
    assert not find_errors(get_payload(root))

    source = etree.parse(sample).getroot()
    assert [e.tag for e in root.iter("*")] == [e.tag for e in source.iter("*")]
