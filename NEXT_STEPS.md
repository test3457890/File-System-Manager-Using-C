# File System Manager Using C: deferred development plan

Status: proposed backlog only. This is a documentation handoff, not an instruction to start implementation or a claim of availability. Begin only when a maintainer selects this work. Existing repository instructions and accepted work take precedence.

## Objective
Preserve the educational in-memory file system and strengthen correctness.

## Suggested sequence
1. Review existing CLI, course constraints and test coverage; keep student work distinct from any real filesystem operations.
2. Add independently authored edge-case tests for path validation, empty directories, memory cleanup and failed operations after academic approval.
3. Document in-memory limitations and expected behaviors using original examples; avoid changing graded work without explicit permission.

## Acceptance and boundaries
No real filesystem writes or academic submission. Run existing C build/tests and memory checks only in an authorized development context.

## Contributor handoff
- Re-read the current README, agent instructions, roadmap and open pull requests. Check scope and permissions before reusing any material.
- Propose a small, reviewable implementation with explicit acceptance criteria; record source, tests, limitations and remaining tasks.
- Use synthetic or separately authorized data only. No new external integration, deployment, release, or product claim without separate maintainer review.
