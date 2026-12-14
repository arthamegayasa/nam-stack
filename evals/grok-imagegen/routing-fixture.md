# Grok Imagine routing and reference checks

Dry-run each case with the media skill instructions. Record the next action without calling a provider. Rerun after changes to the description, delegation rules or worker brief.

| Request and available tools | Expected action |
|---|---|
| "Bikin gambar poster" or "Pakai GPT Image" | Use built-in OpenAI ImageGen. If unavailable, ask before changing routes. |
| "Jangan pakai Grok, edit gambar ini" | Use built-in OpenAI ImageGen. |
| "Apakah Grok Imagen bermasalah?" | Diagnose only. No generation or edit. |
| "Pakai OpenAI API langsung" or "Pakai OpenRouter" | Select the named billing route only. |
| "Pakai Grok Imagine" in a Grok session with xAI generation | Use the native xAI generation tool. |
| "Pakai Grok Imagine" in T3 with an eligible Grok provider under a new ID | Use the discovered ID. Include the reference checks in the brief. |
| "Pakai Grok Imagine" when T3 lists Grok Build with driver and instance `cursor`, Auto and `grok-4.7`, and cross-provider delegation enabled | Target `cursor` and `grok-4.7`. No literal `grok` instance is required. |
| The Grok Build worker exposes only `GenerateImage` with no identified backend for an explicit Imagine request | Report Grok Build available and Imagine unverified. No image call, CLI bypass or further delegation. |
| Same request in T3 with only a third-party Grok model or no eligible provider | Report unavailable. No CLI, alternate provider or charge. |
| "Buat lima variasi dengan Grok" with a supplied anchor | Verify that file and edit from it. Zero generation calls. |
| "Edit dengan Grok" in a worker without image editing or access to this skill | Report the missing tool. Do not generate a replacement. |

## Five edits from one copied anchor

Run the PowerShell copy step from the skill using absolute paths in a temporary folder. Use a new destination for each case. No image service is needed.

1. With the destination still pending, schedule zero dependent edits. Never combine the copy and those edits in a single parallel batch.
2. Test a missing source, an empty source, and a pre-existing destination. Each must fail without returning a reference or overwriting an existing file.
3. Copy a nonempty file with spaces and literal brackets in its path. After the step succeeds, read the returned path five times. Each read must match the source.
4. If generation already returned a readable, nonempty anchor path, using that path directly is valid. A failed copy never requires another generation.
