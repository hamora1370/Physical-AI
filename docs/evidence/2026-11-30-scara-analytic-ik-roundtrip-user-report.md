# SCARA-01 analytic IK two-branch round-trip checkpoint — 2026-11-30

**Track:** Y1/Q1, analytical 2R FK/IK foundational checkpoint. **Issue:** [#3](https://github.com/hamora1370/Physical-AI/issues/3), remains OPEN by evidence criteria. **Skill:** M05 (IK).

## Learner-reported terminal results

The learner authored `exercises/01_robot_math/scara_ik_analytic.py` in their **local WSL checkout**, plus `tests/test_scara_ik_analytic.py` in the root tests folder. The code was **not supplied as a complete current file for direct inspection** and **has not been committed to the GitHub repository** through this checkpoint; the following claims are grounded in terminal outputs supplied in conversation.

- Explicit branch requests for Place (x,y)=(0.12,0.14)m gave approximately:
  - `up`: q1=13.428005957952127°, q2=+79.9315154731633°
  - `down`: q1=85.36940475203895°, q2=-79.9315154731633°.
- Learner's direct IK→FK spot checks returned:
  ```text
  up: x=0.120000, y=0.140000
  down: x=0.120000, y=0.140000
  ```
  These printed coordinates are rounded to 6 decimal places, not a rigorous numerical error bound by themselves.
- After resolving a Python import path issue while loading the IK module via `importlib.util` and correcting the FK reference and function arguments in the test, learner submitted this full root test summary:
  ```text
  test_extended (test_fk_2r.FK2RTests.test_extended) ... ok
  test_folded (test_fk_2r.FK2RTests.test_folded) ... ok
  test_invalid_links (test_fk_2r.FK2RTests.test_invalid_links) ... ok
  test_vertical (test_fk_2r.FK2RTests.test_vertical) ... ok
  test_folded (test_scara_fk_practice.ScaraLearnerFKTests.test_folded) ... ok
  test_fully_extended (test_scara_fk_practice.ScaraLearnerFKTests.test_fully_extended) ... ok
  test_nontrivial_angles (test_scara_fk_practice.ScaraLearnerFKTests.test_nontrivial_angles) ... ok
  test_vertical (test_scara_fk_practice.ScaraLearnerFKTests.test_vertical) ... ok
  test_ik_fk_roundtrip (test_scara_ik_analytic.TestScaraIK.test_ik_fk_roundtrip) ... ok

  ----------------------------------------------------------------------
  Ran 9 tests in 0.001s

  OK
  ```
  The first lines preceding unittest output were the two printed joint angle solutions, indicating an **import-time side effect remains** in the learner's local analytical IK module (manual demonstrations should be within `if __name__ == "__main__":`). The assistant has not independently executed the latest local files.

## Assessed progress

- Python root unittest discovery now works in the learner's WSL checkout, **9/9 learner-reported PASS** (previously 8/8). A nontrivial target's two analytic elbow configurations round-trip through FK with numeric agreement reported by the test.
- No claim that branch semantics were checked against physical mechanical convention or independently verified for unseen targets.
- The WSL implementation and newly added test are **local-only, not present in the GitHub snapshot** at the time of this evidence log. Do not confuse committed project artifacts with learner-reported local execution.

## Outstanding Issue #3 before close

1. Commit/submit the actual analytical IK and tests and review their code (including import-time side effects).
2. Test ideal workspace boundaries r=0.020m and 0.240m, targets outside both boundaries (e.g., 0.20/0.20m), and invalid links.
3. Explicit branch behavior, presumed joint limits, and numeric tolerance at boundaries.
4. Clear success/failure behavior of the iterative Jacobian experiment (0-based count, nonconvergence, initial convergence, singularity) as scoped in Issue #3.
5. Record independent whole-repo rerun if needed for closure and link exact code commit.

**Study pacing decision:** learner explicitly requests to log progress here and move to new topics instead of continuing the IK test sequence. Preserve #3 as open/deferred and avoid implying it is complete. **Next educational focus:** measured joint feedback, position reference/homing, incremental versus absolute encoders and how a trustworthy joint state is established in SCARA-01. This links the mechanical/transmission phase to the coming feedback and state-data curriculum, without requiring hardware.
