from pathlib import Path

from lxml import etree

from nfe.models.mdfestatusservico import (
    MDFeStatusServicoSoap12mdfeStatusServicoMDFoutput,
)
from nfe.models.nfestatusservico4 import (
    NFeStatusServico4Soap12nfeStatusServicoNFoutput,
)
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


def assert_soap_bindings(xml_parser, xml_serializer, name, clazz):
    sample = here.joinpath(f"{name}.xml")
    payload = xml_parser.from_path(sample, clazz)
    result = xml_serializer.render(payload)

    output = here.joinpath(f"{name}.xsdata.xml")
    if output.exists():
        assert output.read_text() == result
    else:
        output.write_text(result)

    return etree.parse(str(output))


def test_nfe_status_soap12_bindings(xml_parser, xml_serializer):
    tree = assert_soap_bindings(
        xml_parser,
        xml_serializer,
        "nfe_status",
        NFeStatusServico4Soap12nfeStatusServicoNFoutput,
    )
    ret = tree.find(".//{http://www.portalfiscal.inf.br/nfe}retConsStatServ")
    xsd = here.joinpath("schemas/retConsStatServ_v4.00.xsd")
    schema = etree.XMLSchema(etree.parse(str(xsd)))
    assert schema.validate(ret), schema.error_log


def test_mdfe_status_soap12_bindings(xml_parser, xml_serializer):
    assert_soap_bindings(
        xml_parser,
        xml_serializer,
        "mdfe_status",
        MDFeStatusServicoSoap12mdfeStatusServicoMDFoutput,
    )
