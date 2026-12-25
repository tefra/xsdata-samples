# [NeTEx](https://github.com/TransmodelEcosystem/NeTEx) - Network Timetable EXchange

## Notes

- Follows the stable `v2.0` branch
- Auto generated models with clusters style and relative imports
- Verify bindings from all the `examples/functions` samples and 18 of
  `examples/standards`
- NeTEx 2.0 restricts `nameOfRefClass` to a smaller enum in every reference type, mypy
  sees them as unrelated types and the `assignment` check is off for this suite

## Invoke Commands

```console
$ inv netex.build
$ inv netex.test
$ inv netex.mypy
```
