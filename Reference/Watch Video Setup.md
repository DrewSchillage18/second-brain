# Watch Video Setup

How Claude watches videos for me: free, no API keys, on the Mac, saved into this vault. Set up 2026-12-21/22.

## Parts
- **`watch-video` plugin** (by Marcin Sufa): downloads the video, extracts frames, gets a transcript (the video's captions if it has them, otherwise transcribed on the Mac).
- **`watch-to-obsidian` skill** (in `~/.claude/skills/watch-to-obsidian`): runs it, reads every frame, saved a note under [[Watched Videos]].
- **Tools:** Homebrew, `ffmpeg`, and Python 3.13 in `~/.watch-video/venv` with `faster-whisper`, `yt-dlp` and `av<19`; speech model `small.en` downloaded.

## Why this one
I wanted no payment and no keys. The other plugin, `watch` (by Taoufik), has far more GitHub stars (1,317 vs 21) but needs a Groq or OpenAI key when a video has no captions.

## Gotchas
- Python 3.15 is too new for `faster-whisper`; `av` 19 crashes it.
- Claude's sandbox is allowed to write to the Watched Videos folder only (added 2026-12-22), so saving needs no Terminal step.
- On-Mac transcription is less accurate than captions.
- YouTube downloads need the sandbox to allow these hosts: `www.youtube.com`, `youtube.com`, `youtu.be`, `*.googlevideo.com`, `*.ytimg.com`. Checked 2026-12-28; the first try was blocked.
- `report.docx` needs `python-docx` in the venv (`~/.watch-video/venv/bin/pip install python-docx`). Not installed 2026-12-28. Optional: the Markdown and HTML reports are still made.
