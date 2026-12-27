# PUSHING — how to publish this repository

The repository is **prepared but NOT pushed**. We cannot push for you — you must do it
against **your own GitHub account** (we do not have, and must not hold, your remote URL or
credentials). Everything below assumes you are in the repo directory:

```
F:\GoldBach\hpe_work\repo
```

> If the working directory is different, replace the `cd` line accordingly.

---

## 0. What was already prepared for you

- The full repo tree (README / STATUS / PUSHING / LICENSE / CITATION.cff / `.gitignore`,
  `paper/`, `lean/`, `lines/`, `data/`, `scripts/`, `docs/`).
- A local `git init` + staged tree + initial commit **may already exist** (see step 2).
- Build artifacts (`*.olean`, `*.exe`, `*.obj`, `*.pyc`, `*.log`, `*.aux`, `*.out`,
  `*.toc`, `__pycache__/`), raw scan dumps > 1 MB, and the third-party CLI harness
  (`prove_a/cli_inspect/`) were **excluded** at build time and are listed in `.gitignore`.
- **No credentials, tokens, or desk secrets are included** (verified by scan).

---

## 1. Prerequisites

- `git` installed (`git --version`). Verified present in this environment
  (`2.56.0.windows.2`).
- A GitHub account, and (for push) either HTTPS with a Personal Access Token or SSH keys.

---

## 2. Initialize (if not already done)

```powershell
cd F:\GoldBach\hpe_work\repo
git init
git add -A
git status          # review: should show the tree staged, no binaries/secrets
git commit -m "L-goldbach-hpe18v-peaks: campaign record (claim OPEN, no proof)"
```

If `git commit` complains about identity, set a local identity first (use **your own**):

```powershell
git config user.name  "Your Name"
git config user.email "your@email.example"
```

> If a commit was already prepared with a placeholder identity, reset it to your own
> before pushing:
> `git commit --amend --reset-author --no-edit`

---

## 3. Create the remote (empty repository)

On GitHub: **New repository** → name it (e.g. `L-goldbach-hpe18v-peaks`) → **do NOT**
initialize it with a README / license / `.gitignore` (this repo already has them) →
**Create repository**. Copy the remote URL (`https://github.com/<you>/<repo>.git`).

---

## 4. Push

```powershell
cd F:\GoldBach\hpe_work\repo
git branch -M main
git remote add origin https://github.com/<you>/<repo>.git
git push -u origin main
```

With SSH instead: `git remote add origin git@github.com:<you>/<repo>.git`.

---

## 5. Checklist before/after push

- [ ] `README.md` "Authors" — replace placeholders with real names (the paper marks
      "作者占位" / authors placeholder). Update `CITATION.cff` accordingly.
- [ ] `LICENSE` — confirm MIT+CC-BY-4.0 dual notice is what you want.
- [ ] Confirm **no file contains credentials** (`git grep -nEi "token|secret|password|BEGIN .*PRIVATE KEY"`).
- [ ] The arXiv paper is **not** a finished submission; if you later finish it, put it in
      `paper/` (or `arxiv/`) and update `paper/README.md`.

## 6. If you must push from a machine without git

Re-zip the repo folder and upload it as a GitHub repository via the web UI
(Add file → Upload files), or run the `git init … push` commands above on any machine
with git and network access. The tree is self-contained and needs no other preparation.
