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
| "Pakai Grok Imagine" with only Grok Build's `GenerateImage` and no image model field | Call once for the requested image. Use the returned original path and check its C2PA creation action before conversion. |
| Same request with an explicitly different image backend | Stop before calling the tool. |
| A PNG request returns a JPEG in the worker assets folder | Verify the original JPEG, preserve it, and convert a copy if needed. |
| A requested variant has a readable source and the tool supports `reference_image_paths` | Pass the absolute path in that field. Preserve the distinction between a guided variant and an exact edit. |
| "Pakai Grok Imagine" in T3 with only a third-party Grok model or no eligible provider | Report unavailable. No CLI, alternate provider or charge. |
| "Buat lima variasi dengan Grok" with a supplied anchor | Verify that file and pass it to each variant call. No new anchor. |
| "Edit dengan Grok" in a worker without image editing | Report the missing tool. Do not generate a replacement. |
| A headless worker cannot load the skill and has only an unidentified `image_gen` tool | The brief requires xAI and operation checks. Stop before any image call. |

## Original output

Run `uv run --no-project skills/media/grok-imagegen/scripts/inspect_image.py <original>` on a preserved Grok Build JPEG when available. Do not commit user images.

- The 2026-12-14 example reports valid integrity, Grok Imagine as creator, and an untrusted signer. Do not claim independent signer verification.
- Change a byte in the image data of a disposable copy. The integrity check must fail and the helper must withhold the creator.
- Missing files or manifests give no attribution. Do not retry generation or switch providers.

## Five edits from one copied anchor

Run the PowerShell copy step from the skill using absolute paths in a temporary folder. Use a new destination for each case. No image service is needed.

1. With the destination still pending, schedule zero dependent edits. Never combine the copy and those edits in a single parallel batch.
2. Test a missing source, an empty source, and a pre-existing destination. Each must fail without returning a reference or overwriting an existing file.
3. Copy a nonempty file with spaces and literal brackets in its path. After the step succeeds, read the returned path five times. Each read must match the source.
4. If generation already returned a readable, nonempty anchor path, using that path directly is valid. A failed copy never requires another generation.
