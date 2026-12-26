from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.registry_interface_type import RegistryInterfaceType
from sdmx_ml.models.submit_structure_response_type_1 import (
    SubmitStructureResponseType1,
)

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/message"


@dataclass(frozen=True, kw_only=True)
class SubmitStructureResponseType2(RegistryInterfaceType):
    """
    SubmitStructureResponseType defines the structure of a registry submit
    registration response document.
    """

    class Meta:
        name = "SubmitStructureResponseType"

    choice: SubmitStructureResponseType1 | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SubmitStructureResponse",
                    "type": SubmitStructureResponseType1,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/message",
                },
            ),
        },
    )
