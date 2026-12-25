import hashlib
from pathlib import Path

import pytest
from lxml import etree

from netex.models import PublicationDelivery

here = Path(__file__).parent
output = here.joinpath("output")
functions = here.joinpath("NeTEx/examples/functions")
standards = here.joinpath("NeTEx/examples/standards")
samples = [str(sample.relative_to(functions)) for sample in functions.rglob("*.xml")]
# The documents that add the most fields for their size, all of them are 52MB
standard_samples = [
    "efp/FX-PI-01_ParisExample.xml",
    "efp/NO_RailExample.xml",
    "epiap/EPIAP_Accessibility_Chur_V08_vehicletypes.xml",
    "epiap/epiap_test_Crossing_Equipment.xml",
    "epip/epip_common_profile.xml",
    "fxc/FX-PI-01_UK_MB_LINE_FARE_MB-Line-1-trip-(Z2Z-basic)_20170101.xml",
    "gbfs/Netex_gbfs_exm1.xml",
    "gtfs/Netex_gtfs_exm1_Shapes_1.xml",
    "gtfs/Netex_gtfs_exm1_Transfers_1.xml",
    "neptune/RATP_Line7bis-extract-2009-NeTEx.xml",
    "noptis/NeTEx_Calendar_TimetableAndVehicleSchedule_PB2.xml",
    "norway/network/FlexibleLine863-with-connection.xml",
    "norway/stops/StopPlace-with-equipment-and-parking_example.xml",
    "tap_tsi/B1_NRT/Netex_tap_tsi_tcvc_carrier_1.xml",
    "tap_tsi/B2_IRT/Netex_tap_tsi_tcvs_irt_1.xml",
    "tap_tsi/Other/Netex_tap_trainhotel_SalesPackage_2.xml",
    "tap_tsi/TAP-SKDUPD-example1-basic.xml",
    "txc/uk_txc_SCWW-86_extract1-with-sections.xml",
]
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
    assert_output(expected, result)


@pytest.mark.parametrize("sample", standard_samples)
def test_standards(sample, xml_parser, xml_serializer):
    ns_map: dict = {}
    obj = xml_parser.from_path(standards.joinpath(sample), PublicationDelivery, ns_map)
    result = xml_serializer.render(obj, ns_map=ns_map)

    expected = output.joinpath("standards", sample)
    expected.parent.mkdir(parents=True, exist_ok=True)
    assert_output(expected, result)


def assert_output(expected, result):
    if expected.exists():
        assert expected.read_text().strip() == result.strip()
    else:
        expected.write_text(result + "\n")


def test_outputs_are_valid():
    # Compiling the schema takes about 20 seconds, skip it when neither
    # the schemas nor the outputs changed since the last validation
    outputs = [
        *(output.joinpath(sample) for sample in samples),
        *(output.joinpath("standards", sample) for sample in standard_samples),
    ]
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
