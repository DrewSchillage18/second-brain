# Vault Backup

The vault is backed up to the private GitHub repository `DrewSchillage18/second-brain`.

**How it runs:** every hour, macOS runs `.automation/backup.sh` (in this vault's hidden `.automation` folder). It saves a new Git version if anything changed, then pushes to GitHub. The scheduled job is named `com.secondbrain.backup` and lives at `~/Library/LaunchAgents/com.secondbrain.backup.plist`.

**Check it's working:** open `/tmp/vault-backup.log` (macOS clears it on restart). Each run adds a dated line ending in "GitHub is up to date."

**Back up right now:** `~/"Library/Mobile Documents/iCloud~md~obsidian/Documents/Second Brain"/.automation/backup.sh`

**Turn it back on (or reload after editing the plist):** `launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.secondbrain.backup.plist`

**Turn it off:** `launchctl bootout gui/$(id -u)/com.secondbrain.backup`

**What it needs (since the move to iCloud on 2026-12-13):**
- `/bin/bash` turned on under System Settings → Privacy & Security → Full Disk Access. Without it, the log shows "Operation not permitted".
- The vault folder must stay named `Second Brain`. When it was renamed on 2026-12-14, every run failed with "No such file or directory" for about 34 hours, and both Claude tasks were skipped.
- The vault's files on disk. Set the folder to "Keep Downloaded" in Finder so iCloud doesn't offload them.

**Sign-in:** a GitHub personal access token saved in the Mac Keychain (entry for github.com). When it expires, pushes fail; make a new token and push once by hand to save it.
