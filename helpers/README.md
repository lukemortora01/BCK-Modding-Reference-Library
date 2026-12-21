# Reusable patterns

Each HELPER entry documents one reusable operation. Specify inputs, return value, caller responsibilities, object lifetime, failure handling, repeat calls and removal. Link supporting evidence and an [example](../examples/README.md). State dependencies explicitly and seek approval before adding any.

Proposed snippets cover [visual punches](HELPER-0001.md) and [storage audio](HELPER-0002.md). Neither has been compiled or tested in game.

## Reliability patterns

- [HELPER-0003](HELPER-0003.md) covers one installation per root, Unity validation, scene and season notifications, event removal and coroutine cancellation.
- [HELPER-0004](HELPER-0004.md) covers owned DOTween handles and delayed callbacks. Pair with [HELPER-0001](HELPER-0001.md) for actual movement.
- [HELPER-0005](HELPER-0005.md) covers a narrow Harmony postfix and opt-in, bounded diagnostics.
- [HELPER-0002](HELPER-0002.md) covers safe audio playback. Recheck after delays and do not replay native feedback.

These are independent examples for adaptation. No shared installation is required. See the [acceptance checklist](../docs/reliability.md).
