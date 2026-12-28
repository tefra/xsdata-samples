from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.item_type import DataConsumer
from sdmx_ml.models.organisation_scheme_type import OrganisationSchemeType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class DataConsumerSchemeType(OrganisationSchemeType):
    """
    DataConsumerSchemeType defines a type of organisation scheme which
    contains only data consumers.

    The data consumer scheme maintained by a particular maintenance agency
    is always provided a fixed identifier and is never versioned.
    Therefore, consumers can be added or removed without have to version
    the scheme. This scheme has no hierarchy, meaning that no organisation
    may define a relationship with another organisation in the scheme.
    """

    choice_1: tuple[DataConsumer, ...] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DataConsumer",
                    "type": DataConsumer,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
        },
    )
    id: str = field(
        init=False,
        default="DATA_CONSUMERS",
        metadata={
            "type": "Attribute",
            "required": True,
            "pattern": r"^(?:[A-Za-z0-9_@$\-]+)$",
        },
    )
