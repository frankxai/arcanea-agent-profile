# Profile Install Compatibility

## Release-safe user path

Until the generic Hermes installer fix is available in stock releases, create an exact manifest-owned stage.

**Windows:**

```powershell
git clone https://github.com/frankxai/arcanea-agent-profile.git arcanea-agent-profile-src
py -3.13 arcanea-agent-profile-src/scripts/stage_distribution.py arcanea-agent-profile-release
hermes profile install ./arcanea-agent-profile-release --name arcanea-agent --alias -y
```

**macOS/Linux:**

```bash
git clone https://github.com/frankxai/arcanea-agent-profile.git arcanea-agent-profile-src
python3 arcanea-agent-profile-src/scripts/stage_distribution.py arcanea-agent-profile-release
hermes profile install ./arcanea-agent-profile-release --name arcanea-agent --alias -y
```

`stage_distribution.py` validates source and staged payloads, copies only `distribution_owned`, rejects symlinks, and excludes VCS/runtime artifacts.

## Updating a staged installation

A local stage does not fetch upstream changes itself. Update the source checkout, recreate the same generated stage, then ask Hermes to update from it.

**Windows PowerShell:**

```powershell
git -C arcanea-agent-profile-src pull --ff-only
Remove-Item -Recurse -Force ./arcanea-agent-profile-release  # generated stage only
py -3.13 arcanea-agent-profile-src/scripts/stage_distribution.py arcanea-agent-profile-release
hermes profile update arcanea-agent -y
```

**macOS/Linux:**

```bash
git -C arcanea-agent-profile-src pull --ff-only
rm -rf ./arcanea-agent-profile-release  # generated stage only
python3 arcanea-agent-profile-src/scripts/stage_distribution.py arcanea-agent-profile-release
hermes profile update arcanea-agent -y
```

Never use the cleanup command on the source checkout or installed user profile.

## Direct GitHub-install caveat

A stock Hermes Agent v0.18.2 runtime was observed copying top-level `.git` metadata from a local distribution checkout into the installed profile. A later `--force` reinstall can then fail on read-only Git object files with `PermissionError: [WinError 5]`.

The Arcanea Hermes fork contains the hardened profile installer commit `f1e3e76bd` (`fix(profile): exclude VCS metadata from distributions`). It excludes VCS metadata, purges stale metadata, and removes read-only trees safely on Windows. This is a **generic Hermes installer fix**, not Arcanea product behavior, and should be upstreamed rather than reimplemented in this profile.

Until the active stock Hermes runtime contains that fix:

- Use `hermes profile update arcanea-agent -y` for normal upgrades; Hermes preserves user-edited `config.yaml` on update unless `--force-config` is requested.
- Treat `profile install --force` as replacement/recovery: user-owned auth, memories, and sessions are protected, but distribution-owned `config.yaml` can reset.
- Treat the shorter direct GitHub command as first-install convenience, not the complete Windows release gate.
- If an old disposable smoke profile already contains `.git`, make it writable and delete the entire disposable profile through `hermes profile delete`; never remove metadata from a real user profile without checking its contents.
- Do not weaken project Git permissions globally.

## Verification gate

A release smoke test must prove:

1. install succeeds from an exact staged payload;
2. all expected profile skills are listed through Hermes;
3. `docs/` and `templates/` are present;
4. installed profile has no `.git`, `.hg`, `.svn`, `.jj`, or `.bzr` metadata;
5. normal profile update preserves user-edited config;
6. force reinstall succeeds on Windows and preserves user-owned auth, memory, and sessions;
7. documentation warns that forced reinstall may replace distribution-owned config.
