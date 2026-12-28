# AIGROW model provider for Dify

Use [AIGROW](https://aigrow.gg/ai-api) models in Dify. AIGROW is a prepaid API with one key for Claude, GPT, Gemini,
Grok, Qwen, Kimi, MiniMax and GLM models, served on an OpenAI-compatible endpoint at `https://aigrow.gg/v1`.

Source repository: https://github.com/guglielmo-io/dify-plugin-aigrow

## What it adds

- **One key, several vendors.** Switching from Claude to GPT, Gemini, Grok, Qwen, Kimi, MiniMax or GLM is a model ID
  change on the same key, so a primary and a fallback model can be set up in Dify without a second integration.
- **Published model checks.** A fixed battery of questions and the reported token counts are compared with a reference:
  Anthropic's API for Claude, the same model through OpenRouter for the others. The results, with dates, are at
  https://aigrow.gg/ai-api/genuine-models.
- **Metered prepaid credit.** Usage is metered per request, streamed or not, against prepaid credit, and shown in the
  AIGROW usage dashboard.

## Setup

1. Create an API key at https://aigrow.gg/dashboard/api. Requests are paid from prepaid credit.
2. In Dify, open **Settings** → **Model Provider**, install **AIGROW** and paste the key.
3. Pick a model in any app, for example `claude-haiku-5.5`.

The plugin needs outbound HTTPS access to `aigrow.gg`.

## Models

Seventeen models are predefined, all with tool calling and image input:

| Model ID | Family | Context |
| --- | --- | --- |
| `claude-haiku-5.5` | Anthropic Claude | 1,000,000 |
| `claude-sonnet-5.6` | Anthropic Claude | 1,000,000 |
| `claude-sonnet-5.5` | Anthropic Claude | 1,000,000 |
| `claude-opus-5.6` | Anthropic Claude | 1,000,000 |
| `claude-opus-5.5` | Anthropic Claude | 1,000,000 |
| `gpt-6.2-sol` | OpenAI GPT | 1,050,000 |
| `gpt-6.3-astra` | OpenAI GPT | 1,050,000 |
| `gpt-6.2-astra` | OpenAI GPT | 1,050,000 |
| `gemini-helium` | Google Gemini | 1,048,576 |
| `gemini-4-neon` | Google Gemini | 1,048,576 |
| `gemini-3.8-flash` | Google Gemini | 1,048,576 |
| `grok-4.7` | xAI Grok | 500,000 |
| `qwen4-max` | Qwen | 1,000,000 |
| `qwen3.8-max` | Qwen | 1,000,000 |
| `kimi-k3.1-pro` | Kimi | 1,048,576 |
| `minimax-m4` | MiniMax | 1,000,000 |
| `glm-5.4` | Z.ai GLM | 1,000,000 |

Any other model in `https://aigrow.gg/v1/models` (public, no key needed) can be added through **Add Model** with its
exact ID. Prices per token are listed at the same address and on https://aigrow.gg/ai-api.

## Privacy

See [PRIVACY.md](PRIVACY.md). The plugin only talks to `https://aigrow.gg/v1`.

## Support

hello@aigrow.gg, or open an issue in the source repository.
