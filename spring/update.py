"""Copy the schemas and the valid documents from checkouts of the Spring repos.

usage: python -m spring.update path/to/spring-integration path/to/spring-framework
"""

import shutil
import sys
from pathlib import Path

from lxml import etree

from spring.test_bindings import here, load_schema

SCHEMAS = "src/main/resources/org/springframework"


def main(integration: Path, framework: Path) -> None:
    for name in ("schemas", "samples"):
        shutil.rmtree(here / name, ignore_errors=True)
        (here / name).mkdir()

    core = integration / "spring-integration-core" / SCHEMAS
    beans = framework / "spring-beans" / SCHEMAS
    shutil.copy(core / "integration/config/spring-integration.xsd", here / "schemas")
    shutil.copy(beans / "beans/factory/xml/spring-beans.xsd", here / "schemas")
    shutil.copy(beans / "beans/factory/xml/spring-tool.xsd", here / "schemas")

    schema = load_schema()
    for path in sorted(integration.glob("*/src/test/*/**/*.xml")):
        if b'schema/integration"' not in path.read_bytes():
            continue

        try:
            valid = schema.validate(etree.parse(path))
        except etree.XMLSyntaxError:
            valid = False

        if valid:
            parts = path.relative_to(integration).parts
            target = here.joinpath("samples", *parts[4:])
            target.parent.mkdir(parents=True, exist_ok=True)
            assert not target.exists()
            shutil.copy(path, target)


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
