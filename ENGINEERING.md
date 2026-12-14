[← Back to the profile](README.md)

# Four failure cases I test for

## A good edit followed by a bad call

A model proposes writing `item.txt`, then reading from line `"1"`. The read tool expects a number. If the runner validates each call just before it runs, the file can change before the runner discovers the bad argument.

In **YED1Z**, I validate the batch before preparing a plan. The test expects the invalid read to reject both proposals. This check covers preparation. Once a tool starts, recovery is a different problem.

The runner records an operation ID and a digest of the request. If the same request comes back with a stored result, the runner can return it. If the operation is still in doubt, the runner stops and preserves the receipt for inspection. Reusing the ID for a different request is a conflict.

[Batch validation test](https://github.com/0xfunboy/yed1z/blob/f213d82c50974818028968c01049fba7a280ff64/tests/action-kernel.test.ts#L24-L45) · [Runner journal](https://github.com/0xfunboy/yed1z/blob/f213d82c50974818028968c01049fba7a280ff64/src/execution/runner-journal.ts#L85-L105)

I also check what shipped. The [release verifier](https://github.com/0xfunboy/yed1z/blob/592e77aab00afe674447b868d3a57300bc6d859f/scripts/verify-release.ts#L91-L114) compares a fresh build with the published one, then checks the [file hashes](https://github.com/0xfunboy/yed1z/blob/592e77aab00afe674447b868d3a57300bc6d859f/release/SHA256SUMS). Even a README edit changes that inventory. I can update its digest without replacing the evidence from the original build.

## A browser stops answering

In **AXENRA**, I simulate a restart after a browser operation begins, before the result arrives. The new task manager loads the same store. The task should read `interrupted` and the receipt should read `unconfirmed`. A retry with the old request ID retrieves the existing record. A new ID cannot silently repeat the action.

There is a second trap. A check from a previous page can still say “passed.” I test what happens when the check belongs to an earlier generation, refers to a different expectation or carries no timestamp. Only fresh evidence for every requested check can complete verification.

[Restart and verification tests](https://github.com/0xfunboy/AXENRA/blob/a278654e75a674ff36ff17e026d0f4cfee04fbeb/internal/taskboard/store_test.go#L107-L173) · [Evaluation scope](https://github.com/0xfunboy/AXENRA/blob/a278654e75a674ff36ff17e026d0f4cfee04fbeb/docs/VALIDATION.md)

## A listed encoder fails on its first frame

A build of FFmpeg can include a hardware encoder that the current machine cannot use. In **AIR3 Live**, I ask FFmpeg to encode two synthetic 320 × 180 frames and discard the output. The probe has a ten-second timeout and can be cancelled.

In automatic mode the studio tries NVIDIA NVENC, Intel Quick Sync and then software x264. If the operator explicitly selects an encoder, the studio reports a failed probe directly. This small test checks that encoding starts. A full broadcast still has to sustain the target resolution, frame rate and network load.

[Probe and selection order](https://github.com/0xfunboy/air3live/blob/eeb227ed9b6bd7993efbdab3ee5ddbb9432f2464/studio-broadcast/src/encoder.mjs#L66-L95) · [Cancellation tests](https://github.com/0xfunboy/air3live/blob/eeb227ed9b6bd7993efbdab3ee5ddbb9432f2464/studio-broadcast/test/encoder-cancellation.test.mjs)

## Two players share a name

In **VEIL**, Robin tells a character they like chess. Robin can change their display name, come back later and still be remembered. A second player called Robin should start with a clean slate.

I test this by making the embedding provider return the **same vector for every sentence**. Similarity becomes useless. The only way to retrieve the right memory is to narrow the search to the right room, player and character first. The test also checks which text reached the embedding provider.

[Memory isolation tests](https://github.com/0xfunboy/veil/blob/c7e96da055e26937cb5d4aac2c5b6071eb6f540e/packages/cortex/test/cortex.test.mjs#L16-L45) · [What I adapted from GoonersBot](https://github.com/0xfunboy/veil/blob/c7e96da055e26937cb5d4aac2c5b6071eb6f540e/docs/CORTEX_EXTRACTION.md)
