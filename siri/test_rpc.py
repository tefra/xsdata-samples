from pathlib import Path

import pytest
from lxml import etree

from siri import models

here = Path(__file__).parent
framework = "siri_wsProducer-Framework.xsd"
services = "siri_wsProducer-Services.xsd"


def get_tags(path: Path) -> list[str]:
    return [element.tag for element in etree.parse(str(path)).iter()]


@pytest.mark.parametrize(
    ("sample", "clazz", "location"),
    [
        (
            "check_status_request",
            models.SiriProducerRpcPortCheckStatusInput,
            framework,
        ),
        (
            "check_status_response",
            models.SiriProducerRpcPortCheckStatusOutput,
            framework,
        ),
        (
            "get_stop_monitoring_request",
            models.SiriProducerRpcPortGetStopMonitoringInput,
            services,
        ),
        (
            "get_stop_monitoring_response",
            models.SiriProducerRpcPortGetStopMonitoringOutput,
            services,
        ),
        (
            "get_vehicle_monitoring_request",
            models.SiriProducerRpcPortGetVehicleMonitoringInput,
            services,
        ),
        (
            "get_vehicle_monitoring_response",
            models.SiriProducerRpcPortGetVehicleMonitoringOutput,
            services,
        ),
    ],
)
def test_rpc_bindings(xml_parser, xml_serializer, sample, clazz, location):
    path = here / "samples" / f"{sample}.xml"
    output = here / "output/rpc" / f"{sample}.xml"

    obj = xml_parser.from_path(path, clazz)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(xml_serializer.render(obj))

    assert get_tags(output) == get_tags(path)
    assert xml_parser.from_path(output, clazz) == obj

    wrapper = etree.parse(str(output)).getroot()[0][0]
    schema = etree.XMLSchema(etree.parse(str(here / "SIRI/xsd/wsdl_model" / location)))
    schema.assertValid(etree.ElementTree(wrapper))
