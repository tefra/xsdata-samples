from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_type import OrganisationUnit
from sdmx_ml.models.organisation_scheme_type import OrganisationSchemeType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class OrganisationUnitSchemeType(OrganisationSchemeType):
    """
    OrganisationUnitSchemeType defines a type of organisation scheme which
    simply defines organisations and their parent child relationships.

    Organisations in this scheme are assigned no particular role, and may
    in fact exist within the other type of organisation schemes as well.
    """

    choice_1: tuple[OrganisationUnit, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "OrganisationUnit",
                    "type": OrganisationUnit,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
