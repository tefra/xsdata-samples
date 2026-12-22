from __future__ import annotations

from dataclasses import dataclass

from siri.models.parameters_ignored_error_structure import (
    ParametersIgnoredErrorStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ParametersIgnoredError(ParametersIgnoredErrorStructure):
    """
    Error: Request contained parameters that were not supported by the
    producer.

    A response has been provided but some parameters have been ignored.
    (since SIRI 2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
