from __future__ import annotations

from dataclasses import dataclass

from ihe.models.classification_scheme_type import ClassificationSchemeType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ClassificationScheme(ClassificationSchemeType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
