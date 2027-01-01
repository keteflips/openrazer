# Naga V3 Pro Branch And Tag Tracking

This fork (`keteflips/openrazer`) keeps the Naga V3 Pro branches and tags used
by [Naga Control](https://github.com/keteflips/naga-control). The branches were
renamed on 2026-10-10 without changing their commits or history.

| Branch | Former name | Purpose | Current head |
| --- | --- | --- | --- |
| [`scroll-level-controls`](https://github.com/keteflips/openrazer/tree/scroll-level-controls) | - | Active companion-fork branch for Naga Control 0.6.4; adds five-level scroll acceleration strength and Smart Reel trigger sensitivity on top of the Naga V3 Pro compatibility baseline | `60d312d4` |
| [`naga-v3-pro-compat`](https://github.com/keteflips/openrazer/tree/naga-v3-pro-compat) | `test-pr-2904-edualb` | Earlier PR #2904-derived compatibility baseline for Naga Control (fix3 source, without the scroll level controls) | `6af8abdc` |
| [`naga-v3-pro-legacy`](https://github.com/keteflips/openrazer/tree/naga-v3-pro-legacy) | `add-razer-naga-v3-pro-support` | Earlier custom implementation and its historical validation records | `c92d148a` |

`master` tracks upstream OpenRazer and is not the backend for Naga Control.
The active default branch of this fork is `scroll-level-controls`.

## Active pin and compatibility baseline

Naga Control's canonical pin is in `buildpython/openrazer_packages/pin.conf` in
[`keteflips/naga-control`](https://github.com/keteflips/naga-control). For
Naga Control 0.6.4 it is:

- Repository: `keteflips/openrazer`
- Branch: `scroll-level-controls`
- Commit: `60d312d4511563016b2eede94bf1a5d50663cbc0`
- Package version: `3.12.1.pr2904.fix3-1`

That commit adds Naga V3 Pro five-level scroll acceleration strength and Smart
Reel trigger sensitivity (driver attributes, daemon D-Bus methods, and Python
client properties) on top of the earlier fix3 compatibility baseline at
`6af8abdce9fae433e53ac187615263b43a54e525`. Naga Control requires those extra
capabilities; upstream OpenRazer packages do not expose them.

The annotated source tag
[`naga-v3-pro-compat-v1`](https://github.com/keteflips/openrazer/tree/naga-v3-pro-compat-v1)
points to `26b0eeb5ed70d638fa3528851adcd5e58369a7f5`, the earlier fix2
compatibility baseline. It replaces the briefly created `v1` tag, which was
removed to avoid ambiguous upstream-style tag names. Use the
`naga-v3-pro-compat-vN` namespace for future compatibility baseline tags; do
not move an existing baseline tag when its branch advances. This source tag is
not an upstream OpenRazer release or a Naga Control application release.

To inspect or build the active pinned source in a clone:

```bash
git fetch origin
git switch --detach 60d312d4511563016b2eede94bf1a5d50663cbc0
git rev-parse HEAD   # 60d312d4511563016b2eede94bf1a5d50663cbc0
```

For copy-and-paste installation of both Naga Control and this fork, see the
[repository README](../README.md#install-both-repositories-copy-and-paste).
For manual Arch packaging see
[canonical Arch packaging](../packaging/arch-canonical/README.md). The branch
names and source tags do not establish hardware acceptance.

Future improvements follow the
[local dock and 8 kHz implementation plan](naga-v3-pro-dock-8k-implementation-plan.md).
`scroll-level-controls` is the active Naga Control companion branch;
reference-derived changes require local regression/hardware validation and
explicit approval before remote promotion.
