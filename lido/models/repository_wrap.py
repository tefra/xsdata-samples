from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.repository_set_complex_type import RepositorySetComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class RepositoryWrap:
    """
    - ab: A wrapper for structured information about the repository or
      location.
    - ab: Repository/Location Wrapper

    :ivar repository_set: A set of elements for the identification, name
        and location of the repository that is responsible for the
        object/work in focus, or the geographic place where a stationary
        object/work, such as a building, is currently or was formerly
        located.

        Repeated if there are several designations known, or if former
        repositories or geographic places should be listed.

        Repository/Location Set
    """

    class Meta:
        name = "repositoryWrap"
        namespace = "http://www.lido-schema.org"

    repository_set: list[RepositorySetComplexType] = field(
        default_factory=list,
        metadata={
            "name": "repositorySet",
            "type": "Element",
        },
    )
