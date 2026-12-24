# [Crossref](https://www.crossref.org/documentation/schema-library/schema-versions/) Metadata deposit schema

## Highlights

- Metadata deposit schema 5.5.0 with the official best practice examples
- Complicated MathML schemas
- Namespace-clusters

## Known limitations

- The schema uses XSD 1.1 assertions that lxml doesn't support, the outputs are not
  validated against it

## Invoke Commands

```console
$ inv crossref.build
$ inv crossref.test
$ inv crossref.mypy
```
