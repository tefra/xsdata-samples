# [LIDO](https://lido-schema.org) - Lightweight Information Describing Objects

The CIDOC standard for describing museum objects, version 1.1.

## Notes

- Auto generated models with clusters style and compound fields
- The [filters](https://xsdata.readthedocs.io/en/latest/codegen/config/#filter-settings)
  include the LIDO namespace and exclude GML, which LIDO only uses for coordinates. That
  generates about 5,900 lines instead of 42,600
- `samples` has the three official examples for version 1.1, unmodified. All of them
  have GML, it's kept in generic objects
- The output is validated against the schema and has the same elements as the sample, in
  the same order

## Sources

- [LIDO 1.1 schema](https://lido-schema.org/schema/v1.1/lido-v1.1.xsd), ICOM-CIDOC LIDO
  Working Group, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- [LIDO examples](https://cidoc.mini.icom.museum/working-groups/lido/lido-overview/examples/),
  the records are marked as
  [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)
- [GML 3.1.1](https://schemas.opengis.net/gml/3.1.1/) schemas, Open Geospatial
  Consortium,
  [OGC software license](https://www.ogc.org/about-ogc/policies/software-licenses/)

The schemas were saved with `xsdata download`.

## Invoke Commands

```console
$ inv lido.build
$ inv lido.test
$ inv lido.mypy
```
