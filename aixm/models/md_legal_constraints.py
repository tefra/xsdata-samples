from __future__ import annotations

from dataclasses import dataclass

from aixm.models.md_legal_constraints_type import MdLegalConstraintsType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class MdLegalConstraints(MdLegalConstraintsType):
    class Meta:
        name = "MD_LegalConstraints"
        namespace = "http://www.isotc211.org/2005/gmd"
