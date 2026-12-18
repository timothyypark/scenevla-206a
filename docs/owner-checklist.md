# Open verification items

This checklist tracks claims and report artifacts that still need project-owner input. The final presentation is the primary record for the physical system; simulator documentation is not treated as hardware evidence.

## Highest priority for course submission

- [ ] Supply at least one publicly viewable, approved physical demonstration video, plus photographs of the vehicle and test setup. Presently the deck is linked, not embedded. If applicable, include a failure demo and intervention description.
- [ ] Identify the exact physical airframe, components, motion capture setup, electrical/wiring diagram, input/output interfaces, PID axes/loop rates/gains, waypoint format and planner integration. Supply BOM, CAD/datasheets, robot descriptions, launch files, and physical implementation code or pseudocode if available.
- [ ] Resolve slide 16 benchmark lineage: presented Scene 1 5/9 vs 6/9 and Scene 2 2/22 vs 20/22. Identify checkpoint IDs, rollout definitions, trial IDs and scorer. Repository-confirmed cohorts remain separately reported.
- [ ] Provide Timothy Park and Surya Suresh's approved short bios, responsibilities and contribution split. Confirm what was done prior to the course, what was performed during the final project and acknowledgments.
- [ ] Confirm original design targets, physical success criteria and robustness, durability, cost and efficiency requirements. Report whether they were met and specific integration issues.

## Evidence to strengthen technical claims

- [ ] Provide dynamics identification/validation: reference airframe versus demo airframe, parameter measurement procedure, matched simulated and real input responses, trajectory/attitude errors, and any validation plots. Do not claim a quantitative dynamics match without this.
- [ ] Clarify Gaussian splat capture/reconstruction settings, metric scaling, camera calibration/extrinsics and corresponding real/sim views.
- [ ] Confirm checkpoint training lineage, exact dataset release, split, prompt/action representation, training hours, hardware and hyperparameters for the presentation's fine-tuned model.
- [ ] Confirm physical trial count and scoring, latency, tracking errors, attempted/completed/intervened trials if logged. Explain cause of the documented failure if known.
- [ ] Review presentation sharing permissions and consent for all site media and credits. Share an approved public code/data excerpt or grant course staff access to private sources without exposing confidential repository contents.
- [ ] Verify whether the lecture references and evidence map should include additional specific course equations actually implemented. Add only documented connections.
