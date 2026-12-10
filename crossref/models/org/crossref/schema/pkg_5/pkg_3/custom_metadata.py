from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.access_indicators.program import (
    Program as AccessIndicatorsProgram,
)
from crossref.models.org.crossref.clinicaltrials.program import (
    Program as ClinicaltrialsProgram,
)
from crossref.models.org.crossref.fundref.program import (
    Program as FundrefProgram,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_3.assertion import Assertion

__NAMESPACE__ = "http://www.crossref.org/schema/5.3.1"


@dataclass(kw_only=True)
class CustomMetadata:
    """
    Publishers are encouraged to provided any non-bibliographical metadata
    that they feel might help the researcher evaluate and make better use
    of the content that the Crossmark record refers to.

    For example, publishers might want to provide funding information,
    clinical trial numbers, information about the peer-review process or a
    summary of the publication history of the document.
    """

    class Meta:
        name = "custom_metadata"
        namespace = "http://www.crossref.org/schema/5.3.1"

    assertion: list[Assertion] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    program: None | FundrefProgram = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.crossref.org/fundref.xsd",
        },
    )
    program_1: None | AccessIndicatorsProgram = field(
        default=None,
        metadata={
            "name": "program",
            "type": "Element",
            "namespace": "http://www.crossref.org/AccessIndicators.xsd",
        },
    )
    program_2: None | ClinicaltrialsProgram = field(
        default=None,
        metadata={
            "name": "program",
            "type": "Element",
            "namespace": "http://www.crossref.org/clinicaltrials.xsd",
        },
    )
