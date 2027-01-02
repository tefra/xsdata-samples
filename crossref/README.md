# [Crossref](https://www.crossref.org/documentation/schema-library/schema-versions/) Metadata deposit schema

## Highlights

- Metadata deposit schema 5.5.0 with the official best practice examples
- The [filters](https://xsdata.readthedocs.io/en/latest/codegen/config/#filter-settings)
  ignore JATS, the markup of the abstracts, and exclude MathML. That generates about
  24,000 lines instead of 123,000
- The abstracts of the examples are skipped and not written again, everything else is
  complete. None of the examples has a formula
- Namespace-clusters
- Validate the outputs with [xmlschema](https://github.com/sissaschool/xmlschema), the
  schema uses XSD 1.1 assertions that lxml doesn't support

## Invoke Commands

```console
$ inv crossref.build
$ inv crossref.test
$ inv crossref.mypy
```
