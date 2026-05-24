---
name: eyeroll
description: Analyze videos (screen recordings, Loom, YouTube) with AI to diagnose bugs, understand tutorials, and generate structured reports. Use when the user shares a video or asks to watch, analyze, or fix something from a recording.
---

# Eyeroll

AI eyes that roll through video footage — watch, understand, act.

## Use When

- The user shares a video (screen recording, Loom, YouTube, local file) and wants it analyzed.
- The user asks to diagnose a bug from a recording.
- The user wants to understand what a tutorial shows.
- The user says "watch this", "analyze this video", or "fix what's shown here".
- The user explicitly invokes `eyeroll`.

## Prerequisites

```bash
pip install eyeroll[gemini]      # recommended (Gemini Flash)
pip install eyeroll[openai]      # GPT-4o
pip install eyeroll[twelvelabs]  # native video understanding
pip install eyeroll              # Ollama only (free, local)
```

Set the relevant API key:
```bash
export GEMINI_API_KEY=...        # or OPENAI_API_KEY, TWELVE_LABS_API_KEY
```

## Workflow

1. **Watch** — analyze the video and produce a structured report.
2. **Decide** — based on the report's intent (bug, tutorial, feature request, question), choose next action.
3. **Act** — fix the bug, create a skill, summarize the tutorial, or present findings.

## Commands

### Watch (analyze and summarize)

```bash
eyeroll watch <url-or-path>
eyeroll watch ./bug.mp4 --context "checkout broken after PR #432"
eyeroll watch https://loom.com/share/abc123
```

### Fix (watch + diagnose + fix + PR)

```bash
eyeroll watch ./bug.mp4
# Then: grep codebase, find the bug, fix it, run tests, open PR
```

### History

```bash
eyeroll history
```

## Supported Inputs

| Type | Formats |
|------|---------|
| Video | .mp4, .webm, .mov, .avi, .mkv, .flv, .ts, .m4v |
| Image | .png, .jpg, .jpeg, .gif, .webp, .bmp, .heic |
| URL | YouTube, Loom, Vimeo, Twitter/X, 1000+ sites via yt-dlp |

## Backends

| Backend | Best for | API Key |
|---------|----------|---------|
| gemini | Best quality, up to 2GB | GEMINI_API_KEY |
| twelvelabs | Native video understanding | TWELVE_LABS_API_KEY |
| openai | Existing OpenAI users | OPENAI_API_KEY |
| ollama | Free, local, offline | None |

## Verification

Report:
- What the video shows (intent, category, confidence).
- Key evidence (timestamps, screenshots, error messages).
- Recommended action (fix, investigate, inform, create skill).
- Search patterns for coding agents when a code fix is relevant.
