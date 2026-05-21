# CloudStream Extensions Repo

Add this repo to CloudStream:

```
cloudstreamrepo://raw.githubusercontent.com/amarsingh820/lovablecloud/main/repo.json
```

Or paste this URL in **CloudStream → Settings → Extensions → Add repository**:

```
https://raw.githubusercontent.com/amarsingh820/lovablecloud/main/repo.json
```

## Structure

- `repo.json` — plugin manifest array (auto-generated)
- `*.cs3` — prebuilt CloudStream extensions
- `generate_repo.py` — regenerate `repo.json` from the `.cs3` files
- `.github/workflows/build-repo.yml` — GitHub Action that regenerates on push

## Upload

1. Create repo `amarsingh820/lovablecloud` on GitHub (branch `main`).
2. Extract this ZIP and upload **all** files (including `.github/`) to the root.
3. Done — the URL above works immediately.

## Regenerate manually

```
python3 generate_repo.py
```

Credit: original `.cs3` builds from
[phisher98/cloudstream-extensions-phisher](https://github.com/phisher98/cloudstream-extensions-phisher).
