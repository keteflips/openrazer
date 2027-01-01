# Canonical Arch Packages

These local test packages build the driver, daemon, and Python client from one
full commit of the active `scroll-level-controls` branch (the companion fork
required by Naga Control). No working-tree overlays are used. The current
Naga Control pin is `60d312d4511563016b2eede94bf1a5d50663cbc0`, packaged as
`3.12.1.pr2904.fix3-1`. The earlier compatibility baseline remains on
`naga-v3-pro-compat` (`6af8abdc`) and the
`naga-v3-pro-compat-v1` tag (`26b0eeb5`, packaged as `3.12.1.pr2904.fix2-1`).
See [branch and tag tracking](../../docs/naga-v3-pro-branches.md) and the
[README installation section](../../README.md#install-both-repositories-copy-and-paste)
for copy-and-paste Naga Control plus OpenRazer installation. The full SHA
always overrides branch/tag names as the build pin.

Commit and push the intended source revision to the fork before building. From
this directory, with a clean checkout at the desired commit on
`scroll-level-controls`:

```bash
export OPENRAZER_COMMIT="$(git rev-parse HEAD)"
makepkg --verifysource
makepkg --cleanbuild --clean --log
makepkg --packagelist
```

`OPENRAZER_COMMIT` is mandatory and must be a full commit SHA. The Git source
pin is checked before the documented Arch `plugdev` to `openrazer` substitutions.
Each package installs its source SHA in
`/usr/share/doc/<package-name>/source-commit`. Preserve the recipe, build logs,
package archives and hashes, and `.BUILDINFO` for deployment provenance.

The DKMS wrapper selects LLVM for Clang-built kernels and the default compiler
otherwise. Matching kernel headers, DKMS, the relevant compilers, base-devel,
Git, python-setuptools, and the daemon test dependencies must be installed.
All 80 focused regression tests run during the package build. See
[UPGRADE-fix3](UPGRADE-fix3.md) for the fix3 upgrade, rollback, activation,
and verification steps.

Install all three packages together using their exact filenames through a
visible privileged terminal. Do not use the older mutable-overlay recovery
recipe or historical package globs. Coordinate the daemon restart and driver
reload, and verify loaded module source versions against the installed modules.
A reboot is the conservative activation option. Reloading udev rules alone
does not necessarily restore permissions on existing sysfs attributes.

Long-term hardware acceptance requires real idle/wake cycles without daemon
restarts, physical F17 down/up delivery, receiver reconnect, and responsive
pointer/dock behavior. Fake tests and a fresh daemon startup do not prove those
conditions.
