# [IP-XACT](https://github.com/edaa-org/IPXACT-Schema) - 1685-2022

## Notes

- Circular imports: resolved with clusters.
- Elements and ComplexTypes with same name in the same target namespace conflicts.
- Wrapper fields are on, e.g. `pathSegments` becomes
  `path_segments: list[PathSegmentType]` with no wrapper class.

## Invoke Commands

```console
$ inv ipxact.build
$ inv ipxact.test
$ inv ipxact.mypy
```
