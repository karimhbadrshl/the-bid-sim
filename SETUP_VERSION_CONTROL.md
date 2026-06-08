# Version control setup (GitHub Desktop + private GitHub backup)

This lets you track every change to the project, see exactly what changed, and roll back to any earlier version — all through a clickable app, no command line.

## Why we're doing it this way
This folder is synced by OneDrive with "Files On‑Demand," which keeps moving files to the cloud to save space. Git (the tool that tracks versions) needs its internal files to stay on the computer, so we keep the folder always‑local and run everything from your machine with GitHub Desktop.

---

## One‑time setup

1. **Install GitHub Desktop** — go to https://desktop.github.com, download, install, and open it.
2. **Sign in** — when prompted, sign in with your GitHub account. (No account? Create a free one at https://github.com first.)
3. **Keep the folder on this device** — in File Explorer, right‑click the **`AI Skills Simulation`** folder and choose **"Always keep on this device."** Wait for the green tick.
4. **Add the folder as a repository** — in GitHub Desktop:
   - **File → Add local repository…**
   - Browse to `...\Desktop\ai_fluency_sims\AI Skills Simulation` and select it.
   - It will say the directory isn't a Git repository yet — click the **"create a repository"** link it offers.
   - On the *Create a repository* screen: leave the name as is, **Git ignore = None** (this folder already has a `.gitignore`), then click **Create repository**.
5. **Make the first save (commit)** — GitHub Desktop lists all the files as changes. In the bottom‑left box type a summary like **`Initial version`**, then click **Commit to main**.
6. **Back it up to GitHub** — click **Publish repository** (top bar). Keep **"Keep this code private"** ticked. Click **Publish repository**. Done — there's now a private cloud copy.

---

## Everyday use (after we change files)

1. Open GitHub Desktop. The **Changes** tab shows every file that changed; click a file to see exactly what's different (additions in green, removals in red).
2. Type a short summary of what changed (e.g. *"Tightened pricing trap in prototype"*) and click **Commit to main**.
3. Click **Push origin** (top bar) to update the cloud backup.

> Tip: commit whenever you reach a point you might want to return to. Small, frequent commits make it easy to roll back precisely.

---

## Going back to an earlier version

- **See history:** click the **History** tab — every commit is listed with its summary and date.
- **Undo a committed change safely:** right‑click the commit in History → **Revert changes in commit**. This creates a new commit that undoes those changes, without erasing history.
- **Drop changes you haven't committed yet:** in the **Changes** tab, right‑click the file → **Discard changes**.
- **Recover an old version of one file:** open the file in History to view its old contents and copy what you need.

If you ever want a full reset to an exact past point, tell me which commit and I can talk you through it.
