---
name: voice-audition
description: Find, audition, and recommend TTS voices across 9+ providers. Use when the user asks "what voice should I use", "find me a voice", "recommend a voice", or needs to select a TTS voice for a voice agent.
---

# Voice Audition

The casting director for AI voice agents. 697+ voices across 9 providers, semantic search, use-case auditions, cost comparison, and audio samples.

## Use When

- The user asks "what voice should I use" or "find me a voice".
- The user is building a voice agent and needs to pick a TTS provider/voice.
- The user wants to compare TTS costs at scale.
- The user asks to audition or recommend voices.
- The user explicitly invokes `voice-audition`.

## Prerequisites

```bash
pip install voice-audition
voice-audition setup
```

Provider API keys are optional — only needed for the providers you want to use.

## Workflow

1. **Read the codebase** — detect framework (Pipecat, LiveKit, Vapi), existing TTS config, system prompts, and domain.
2. **Interview** (2-4 questions max) — ask only what the code doesn't reveal: use case, feel, voice preference, cost/latency priority, volume.
3. **Search** — `voice-audition search "warm female voice for healthcare" --top-k 10`.
4. **Audition** — `voice-audition audition "fertility clinic for anxious patients" --gender female`.
5. **Cost compare** — `voice-audition costs <monthly-minutes>`.
6. **Generate samples** — use provider APIs to create audio files the user can hear.
7. **Present** — 3 ranked options with reasoning, profile, audio, and ready-to-use config.

## Commands

```bash
voice-audition search "<query>" --top-k 10
voice-audition analyze "<brief>"
voice-audition audition "<brief>" --gender female --candidates 8
voice-audition costs 100000
voice-audition sync
voice-audition enrich
```

## Providers

| Provider | Type | Latency | ~Cost/min |
|----------|------|---------|-----------|
| Cartesia | API | <150ms | $0.015 |
| ElevenLabs | API | 200-400ms | $0.030 |
| Deepgram | API | <100ms | $0.010 |
| OpenAI | API | 200-500ms | $0.020 |
| Rime | API | <100ms | $0.008 |
| PlayHT | API | 200-400ms | $0.020 |
| Kokoro | Self-hosted | ~50ms | Free |
| Piper | Self-hosted | ~30ms | Free |
| Orpheus | Self-hosted | ~80ms | Free |

## Verification

Report:
- Top 3 voices with reasoning tied to the user's context.
- Audio samples (or playground links if no API keys).
- Cost comparison at their expected volume.
- Ready-to-use config for their framework.
