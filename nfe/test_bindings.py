from pathlib import Path

from lxml import etree

from nfe.models.proc_nfe_v4_00 import NfeProc

here = Path(__file__).parent.absolute()
xsd_location = str(here.joinpath("schemas/procNFe_v4.00.xsd"))


def test_bindings(xml_parser, xml_serializer):
    ns_map = {None: "http://www.portalfiscal.inf.br/nfe"}
    sample = here.joinpath("sample.xml")

    payload = xml_parser.from_path(sample, NfeProc)
    result = xml_serializer.render(payload, ns_map=ns_map)

    output = here.joinpath("sample.xsdata.xml")
    if output.exists():
        assert output.read_text() == result
    else:
        output.write_text(result)

    schema = etree.XMLSchema(etree.parse(xsd_location))
    is_valid = schema.validate(etree.parse(str(output)))
    assert is_valid, schema.error_log
