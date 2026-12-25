from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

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

    choice_1: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
