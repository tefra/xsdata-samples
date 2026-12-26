from __future__ import annotations

from dataclasses import dataclass

from sdmx_ml.models.registry_interface_type import RegistryInterfaceType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/message"


@dataclass(frozen=True, kw_only=True)
class SubmitStructureResponseType2(RegistryInterfaceType):
    """
    SubmitStructureResponseType defines the structure of a registry submit
    registration response document.
    """

    class Meta:
        name = "SubmitStructureResponseType"
