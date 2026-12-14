# nam-stack

The agent skills I wrote for my own work, kept in one repo so they install and
update from a single place. They work in Claude Code, Codex, and Grok Build.

## Skills

Built-in OpenAI ImageGen (`imagegen`) is the default for image generation and
editing. The three media skills below require an explicit choice or approval.

| Skill | Category | Say | What it does |
|---|---|---|---|
| `grok-imagegen` | media | "pakai Grok Imagine" | Uses Grok Build or native xAI tools on request and checks Grok Build output for creation metadata. |
| `openrouter-imagegen` | media | "pakai OpenRouter" | Generates images with GPT Image through the OpenRouter Images API, billed to OpenRouter credits. |
| `openai-imagegen` | media | "pakai OpenAI langsung" | Generates and edits images with GPT Image 2.6 Flare through OpenAI's own Image API and `OPENAI_API_KEY`. |
| `whats-next` | engineering | `/whats-next` | Scouts a repo for the five most valuable things to do next, ranked and evidence-backed. |
| `improve-loop` | workflow | "improve loop" | Improves code, a game, a manuscript, a research idea, or any document in rounds: a panel of models reviews, an independent gatekeeper keeps only changes that serve the charter, and the main agent applies them. Rounds, reviewers, and rotation are configurable. |

My book-writing suite lives in its own repo:
[nam-book-studio](https://github.com/arthamegayasa/nam-book-studio).

## Layout

Each skill lives at `skills/<category>/<skill>/SKILL.md`, and its folder name
matches the `name` in its frontmatter.

## Install

With [Skills Manager](https://github.com/xingkongliang/skills-manager):

```bash
skills-manager-cli skills install https://github.com/arthamegayasa/nam-stack/tree/main/skills/media/grok-imagegen
skills-manager-cli skills deploy grok-imagegen --agent claude_code --agent codex
```

Or copy them by hand:

```bash
git clone https://github.com/arthamegayasa/nam-stack
cp -R nam-stack/skills/*/* ~/.claude/skills/   # Claude Code
cp -R nam-stack/skills/*/* ~/.codex/skills/    # Codex
```

## Update

Edit the skill here and merge it to `main`, then pull it into every agent:

```bash
skills-manager-cli skills update <skill>   # or: --all
```

## Requirements

- `grok-imagegen` supports Grok Build's `GenerateImage` in T3 Code and native
  xAI image tools. Headless use outside T3 requires a signed-in [Grok CLI](https://x.ai/cli).
  The optional local C2PA check uses `uv` and the script's pinned Python dependency.
- `openrouter-imagegen`: Python 3.10+ and an `OPENROUTER_API_KEY`.
- `openai-imagegen`: Python 3.10+ and an `OPENAI_API_KEY`; GPT Image models may
  require API Organization Verification on the OpenAI platform.

## License

[MIT](LICENSE)
