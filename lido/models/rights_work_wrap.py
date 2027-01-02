from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.rights_complex_type import RightsComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class RightsWorkWrap:
    """
    - ab: A wrapper for structured information about rights associated with
      the object/work in focus. Rights information about the record and the
      resource is recorded in the respective rights elements.

    Rights information for the record and for resources is recorded in the
    respective rights elements <ns0:ref
    xmlns:ns0="http://www.tei-c.org/ns/1.0" target="#recordRights">Rights
    for Record</ns0:ref> and <ns0:ref
    xmlns:ns0="http://www.tei-c.org/ns/1.0" target="#rightsResource">Rights
    for Resource</ns0:ref>.

    - ab: Rights for Work Wrapper

    :ivar rights_work_set:

        - ab: A set of structured information about rights management.
          May include copyright and other intellectual property
          statements as well as license information about the
          object/work.
        - ab: Rights for Work Set
    """

    class Meta:
        name = "rightsWorkWrap"
        namespace = "http://www.lido-schema.org"

    rights_work_set: list[RightsWorkWrap.RightsWorkSet] = field(
        default_factory=list,
        metadata={
            "name": "rightsWorkSet",
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class RightsWorkSet(RightsComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
