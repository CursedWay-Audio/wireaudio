# Contributing

The [organisation rules](https://github.com/CursedWay-Audio/.github/blob/main/CONTRIBUTING.md)
apply. This file adds what is specific to WireAudio.

## Build

Linux only. Install the headers for ALSA and the GUI, plus `lld` if you use the linker flags
CI uses. On Debian and Ubuntu:

```sh
sudo apt-get install libasound2-dev pkg-config libxcb-render0-dev libxcb-shape0-dev \
  libxcb-xfixes0-dev libxkbcommon-dev libwayland-dev libgl1-mesa-dev lld
```

## Checks

```sh
just lint   # cargo fmt --check and clippy with warnings denied
just test   # workspace tests and the script tests in scripts/ (the latter run locally, not in CI)
just deny   # licences, advisories and sources with cargo-deny (local, not in CI)
```

A pull request needs one required check, `CI passed`, and closes an issue
(`Closes #N`; the label `no-issue` skips this). Rust source files stay at or below 800 lines.
Tests must not need audio hardware.

Releases are automated, see [RELEASING.md](RELEASING.md). Do not edit versions or the
changelog by hand.

## Licence of contributions

WireAudio is licensed under MIT or Apache-2.0, at your option; contributions are accepted on
the same terms.
