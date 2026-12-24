# [AIXM](https://www.aixm.aero) - Aeronautical Information Exchange Model

The EUROCONTROL and FAA standard for aeronautical data, version 5.1.1.

## Notes

- Auto generated models with clusters style and compound fields from
  `AIXM_BasicMessage.xsd`. The curve segments of a geometry need the compound fields to
  keep their order
- `samples` has 35 files of the fictitious Donlon data set, unmodified: the common
  features and the downtown heliport. The repository is 188 MB, so it isn't a submodule
- The samples have thousands of nil elements, many with a `nilReason`
- The output is validated against the schema and has the same elements as the sample, in
  the same order, apart from the nil ones

## Known limitations

- An optional nil element without attributes isn't written. An absent element and a nil
  one are both parsed as `None`
- Nil elements of types with required child elements, like `timeInterval`, lose their
  `nilReason`

## Sources

- [AIXM 5.1.1 schemas](https://www.aixm.aero/schema/5.1.1/message/AIXM_BasicMessage.xsd),
  copyright EUROCONTROL & FAA, BSD license
- [Donlon 2025](https://github.com/aixm/Donlon_2025) samples, copyright EUROCONTROL, BSD
  license
- [GML 3.2.1](https://schemas.opengis.net/gml/3.2.1/) and
  [ISO 19139](https://schemas.opengis.net/iso/19139/20070417/) schemas, Open Geospatial
  Consortium,
  [OGC software license](https://www.ogc.org/about-ogc/policies/software-licenses/)

The schemas were saved with `xsdata download`, which makes the import locations
relative.

## Invoke Commands

```console
$ inv aixm.build
$ inv aixm.test
$ inv aixm.mypy
```
