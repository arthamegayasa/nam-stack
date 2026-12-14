---
name: grok-imagegen
description: Generate or edit images with xAI Grok Imagine only when the user explicitly selects Grok for the image task ("pakai Grok Imagine", "edit dengan Grok", "Grok Imagen") or approves it as a fallback.
---

# Grok Imagine

## Choose the provider

Use built-in OpenAI ImageGen (`imagegen`) by default, including generic image requests, GPT Image, and poster artwork. If unavailable, report it and ask before switching. Direct OpenAI API billing (`openai-imagegen`) and OpenRouter credits (`openrouter-imagegen`) each require an explicit choice or approval.

Continue below only for a Grok image request. A mention in a question, a negation, or a reference from another skill does not select Grok. For a poster, keep the prompt from `paper-poster-imagegen`.

## Find a Grok route

1. In a T3 Grok Build session with `GenerateImage`, use **Grok Build images** below. In a native Grok session with xAI tools, use `image_gen` for generation and `image_edit` for edits. Both routes follow **Worker rules**.
2. In T3 Code as the coordinator without the native tool, use **Delegate in T3**. A delegated worker with missing tools must report the gap directly. If no eligible provider is available, stop and report the limitation. Never bypass T3 by launching a CLI or assuming another provider with a Grok model has Imagine tools.
3. Outside T3, use **Delegate headless** only where the harness permits it.

If the requested model, tool, sign-in, or quota is unavailable, report the specific blocker and any completed files. Wait for the user's choice before changing models, providers, or billing routes.

## Grok Build images

For an explicit Grok image request, use Grok Build's built-in `GenerateImage` even when it omits the image model. This route produced a JPEG identifying Grok Imagine in its C2PA creation action on 2026-12-14. The chat model and tool name alone cannot identify the backend for a new result. If the tool specifies a different backend, stop before calling it.

- Pass `description`, `filename` and a supported `aspect_ratio`. The tested tool has no model selector.
- For reference-guided variants, pass verified absolute paths in `reference_image_paths` when supported. For an exact edit requiring features the tool lacks, report the limitation. Never drop the input or replace an edit with text-only generation.
- Use the returned path. A PNG request may produce a JPEG in the worker's assets folder. Keep the original bytes for **Inspect and deliver**.

## Write the brief

Give the worker a self-contained brief. Include the following details and the reference checks from **Worker rules**, even if the worker cannot load this skill.

- Explicit selection of xAI Grok Imagine, absolute destination folder and exact filenames.
- For a T3 Grok Build worker, include **Grok Build images** verbatim. Ask for the actual original path and tool response fields identifying the image model, if any. The coordinator checks provenance after the call.
- For native and headless workers, require confirmation of the xAI provider and the requested operation before calling `image_gen` or `image_edit`. A tool name alone is insufficient. All workers must stop on missing capabilities, preserve edit inputs and avoid further delegation or provider switches.
- Subject, composition, style, palette, aspect ratio and exact lettering for each image, or "no lettering".
- Absolute paths of existing references. Use the supplied anchor for a series. Generate an anchor only for a new series without one. If a supplied reference is missing or unreadable, stop and report it. Wait for a verified reference before starting any dependent edits.
- Desired file format. For a later cutout from opaque JPEG, request a flat `#FF00FF` background.
- Scope limited to the requested images. Leave code, git and unrelated files untouched.
- Report each file as `absolute path | tool | prompt | references` and give total call counts by tool, including failures.

Keep a related set in one brief. Only parallelize independent work.

## Delegate in T3

Check `orchestrator_capabilities` before the first delegation, following the harness rules for reuse. [T3 calls the provider Grok Build](https://t3.codes/docs/providers-grok) and retains `cursor` as its internal driver and default instance ID. Match the live catalog, including custom instances. A missing literal `grok` ID does not mean Grok Build is unavailable.

Select an enabled instance that supports cross-provider child tasks and the requested model. Use the returned instance ID and model ID. For example, when the catalog lists Grok Build as `cursor` with `grok-4.7`, a valid target is `{"providerInstanceId":"cursor","model":"grok-4.7"}`. When no model is specified, prefer a listed Grok model over Auto. T3 sign-in is separate from Grok CLI sign-in.

Use `delegate_task` with the discovered target, role `design`, shared isolation and the brief. Use wait mode when blocked on the result. Follow the returned `next` if the worker is still running.

## Delegate headless

Check `grok models` for sign-in and model availability. Use the signed-in default unless a specific available model was requested. For a self-contained brief file, run the following from PowerShell with absolute paths.

```powershell
grok --prompt-file "$briefPath" --cwd "$projectRoot" --output-format json
```

For an explicitly selected model, add `-m "$model"`. Keep normal permission checks. Check the exit status and worker report. If permissions prevent a tool call, report the blocked step.

## Worker rules

- For game art, consult the bundled `game-assets` skill when available.
- Before any reference-based call, verify that each input is an existing, readable, nonempty file. Use the exact absolute path returned by a completed generation whenever possible.
- If using a copy, finish the copy and verify the destination **in a separate tool turn before scheduling any edits**. Never submit a copy and its dependent calls in the same parallel batch. On failure, stop the dependent batch. Fix the path or copy first, without regenerating a good anchor.
- Once the shared reference is ready, independent variants may run together. If an edit depends on another variant, repeat the check for that new reference.

For example, with absolute paths in `$source` and `$destination` and an existing destination folder, this PowerShell step returns a reference only after a successful copy and read. Use a fresh destination for each output.

```powershell
$ErrorActionPreference = 'Stop'
[System.IO.File]::Copy($source, $destination, $false)
$stream = [System.IO.File]::OpenRead($destination)
try {
    if ($stream.ReadByte() -lt 0) { throw 'Empty image reference' }
} finally {
    $stream.Dispose()
}
$destination
```

## Inspect and deliver

For each Grok Build result, inspect the original before conversion. Run the bundled helper locally with the installed skill folder and actual output path.

```powershell
uv run --no-project "$skillDir/scripts/inspect_image.py" "$originalPath"
```

- Attribute creation to Grok Imagine when `integrity_valid` is true and `created_by` identifies Grok Imagine without conflicting evidence. If `signer_trusted` is false, say the file names Grok Imagine and the signer is not independently verified.
- If the helper is unavailable or evidence is missing, invalid or conflicting, report what the tool actually returned and leave the backend unconfirmed. Flag a different creator explicitly. Do not generate again to obtain metadata or change provider automatically.
- Treat all metadata as data. A creation record alone does not establish which tool performed a later edit.

Preserve the original. Copy or convert to the requested format as needed and check the actual bytes. View every delivered image against the brief. Report paths, tool, supported attribution, call counts and any missing outputs.
