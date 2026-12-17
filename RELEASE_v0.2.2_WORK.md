# v0.2.2 release work

Base: `release/v0.2.1` at `8bc69e5`. This is an initial assessment of the
locally available branch references; remote references have not been refreshed.
The existing local `TODO_v0.2.2.md` describes a much larger, 100-phase roadmap.

## Started

- Phase 33: binary Brier score and calibration curves, including input validation
  and tests. These functions currently support binary labels 0 and 1 only.

## Branch assessment

- `feature/code`: both branch commits have patch-equivalent commits in the base;
  the local branch was removed. Its remote reference still exists.
- `origin/feature/agent`: its one commit has a patch-equivalent commit in the base.
- `feature/bot`, `feature/fix`, `feature/maths`, and `feature/r`: related pull
  requests were integrated into the base, but some original commits do not have
  exact patch matches. Review the combined changes before deleting these branches.
- `origin/feature/cli`: its work was merged into the earlier release history;
  its original commits do not all have exact patch matches after integration.
  Review before deletion.
- `feature/cli_ui`: contains a separate setup wizard commit with no exact patch
  match. Review and integrate or explicitly retire it before deletion.
- `origin/release/v0.2.0`: historical release reference; retain pending an explicit
  release-retention decision.

Patch equivalence is evidence of integration, not proof that a feature is complete
or that all original behavior remains unchanged. Review and test retained branch
work before accepting it into the release.
