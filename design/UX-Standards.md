# Interface and configuration review

Use [DESIGN-0006](DESIGN-0006.md). Ask a player to predict the result before clicking, then compare that prediction with the effective state.

- **Information.** Compare single, double and multi-digit counts alongside preparation and avoidance. Check small layouts and theme contrast against [native displays](../docs/UI-0001.md). Ensure overlays do not intercept input.
- **Navigation.** Test pointer hover, controller selection, activation and disabled rows separately. Keep essential actions visible without a tooltip. Check delayed help at both edges and dismiss it on focus loss.
- **Configuration.** Group by player task. Hide irrelevant children and explain temporarily unavailable actions. Toggle parents in both directions. Compare [immediate changes](../docs/UI-0006.md) with [draft edits](../docs/UI-0007.md). Reset then cancel, reopen, save, restart and check the effective values. Distinguish cancelling a confirmation from discarding the draft.
- **Continuity.** Edit a [ranked order](../docs/LIVE-0003.md), serve it and switch modes. Compare preview and service. Minimise during opening and return. Verify focus, pause, feedback and visible data belong to the current panel.

A new setting should address a distinct player need. Keep a predictable default when a second control would duplicate an existing choice.
