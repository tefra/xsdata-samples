# [DATEX II](https://docs.datex2.eu) v3.7

The schemas are split in one file per namespace.

## Notes

- Auto generated models with clusters style, the namespaces have circular imports
- Every message is parsed, serialized, validated against the schema and compared to
  `output`

## Sources

- `schemas` are from the [v3.7 downloads](https://docs.datex2.eu/downloads/modelv37/)
- `samples` are responses of the [Digitraffic](https://www.digitraffic.fi/en/) road
  traffic API from 2026-12-24. Source: Fintraffic / digitraffic.fi, license
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- The roadworks, weight restrictions and exempted transports of the same API are not
  included, the responses were invalid against the schema

## Invoke Commands

```console
$ inv datexii.build
$ inv datexii.test
$ inv datexii.mypy
```
