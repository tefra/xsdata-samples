from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDate

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.scn_policy_ref import (
    ScnPolicyRef,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class ScnPolicySet:
    """
    A group of related SCN policies.
    """

    class Meta:
        name = "scn_policy_set"
        namespace = "http://www.crossref.org/schema/5.5.0"

    scn_policy_ref: list[ScnPolicyRef] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    start_date: XmlDate | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
