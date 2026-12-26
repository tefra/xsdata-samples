import gc
import importlib
import json
from pathlib import Path
from typing import Any

import pytest
from xsdata.formats.dataclass.context import XmlContext
from xsdata.formats.dataclass.serializers import (
    JsonSerializer,
    PycodeSerializer,
    TreeSerializer,
    XmlSerializer,
)
from xsdata.formats.dataclass.serializers.config import SerializerConfig
from xsdata.utils.debug import convert

_session_context_data: dict[str, Any] = {}


def pytest_configure():
    # The generated models are long-lived objects, up to millions, scan them rarely.
    # Disabling the collector is not faster and needs ~2.5GB more memory for netex
    gc.set_threshold(100_000, 50, 100)


def pytest_addoption(parser):
    parser.addoption(
        "--output-format",
        action="store",
        default="dataclasses",
        choices=["dataclasses", "attrs", "pydantic"],
        help="Class type format",
    )

    parser.addoption(
        "--dump-context",
        action="store_true",
        default=False,
        help="Dump debug data.",
    )


def pytest_sessionfinish(session, exitstatus):
    """Write accumulated context data once at end of session."""
    # Skip the full collections pytest and the interpreter run on exit
    gc.freeze()

    if not session.config.getoption("--dump-context"):
        return

    if not _session_context_data:
        return

    dump = Path(__file__).parent / "ctx.json"
    with dump.open("w") as f:
        json.dump(_session_context_data, f, indent=4, sort_keys=True)


@pytest.fixture(scope="session")
def output_format(request):
    return request.config.getoption("--output-format")


@pytest.fixture(scope="session")
def xml_context(output_format, request):
    ctx = XmlContext(class_type=output_format)
    yield ctx

    if not request.config.getoption("--dump-context"):
        return

    _session_context_data.update(convert(ctx.cache))


@pytest.fixture
def serializer_config():
    return SerializerConfig(indent="  ", ignore_default_attributes=True)


@pytest.fixture(scope="session")
def parsers(output_format):
    # The pydantic parsers need a lot less memory for big schemas, e.g. netex
    if output_format == "pydantic":
        return importlib.import_module("xsdata_pydantic.bindings")

    return importlib.import_module("xsdata.formats.dataclass.parsers")


@pytest.fixture
def xml_parser(parsers, xml_context):
    return parsers.XmlParser(context=xml_context)


@pytest.fixture
def xml_serializer(xml_context, serializer_config):
    return XmlSerializer(context=xml_context, config=serializer_config)


@pytest.fixture
def code_serializer(xml_context, serializer_config):
    return PycodeSerializer(context=xml_context)


@pytest.fixture
def json_parser(parsers, xml_context):
    return parsers.JsonParser(context=xml_context)


@pytest.fixture
def json_serializer(xml_context, serializer_config):
    return JsonSerializer(context=xml_context, config=serializer_config)


@pytest.fixture
def tree_serializer(xml_context, serializer_config):
    return TreeSerializer(context=xml_context, config=serializer_config)
