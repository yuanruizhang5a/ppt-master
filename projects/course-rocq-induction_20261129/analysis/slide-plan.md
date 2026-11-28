# Induction slide plan

The deck follows the seven `h1.section` headings in `Induction.html`; there are no `h2` subsections. The first slide is the outline. All teaching text uses bullet items. Code stays editable in the source deck’s contrasting code panels. Exercises remain exercises rather than receiving invented solutions.

The source deck is a layout library: reuse slides 3, 53, and 64; omit the other Basics-specific pages. Slide 3 supplies explanation groups, slide 53 supplies an introduction before code, and slide 64 supplies the opening outline.

| Output | Section | Teaching focus | Basics layout |
| --- | --- | --- | --- |
| 1 | Induction | Chapter outline | 64 |
| 2 | Separate Compilation | Import the previous chapter | 53 |
| 3 | Separate Compilation | Build in dependency order | 53 |
| 4 | Separate Compilation | Compile from an IDE and diagnose failures | 3 |
| 5 | Proof by Induction | Why simplification gets stuck | 53 |
| 6 | Proof by Induction | Why destruct is insufficient | 53 |
| 7 | Proof by Induction | The induction principle | 3 |
| 8 | Proof by Induction | Prove right identity for addition | 53 |
| 9 | Proof by Induction | Read the generated proof state | 3 |
| 10 | Proof by Induction | Subtract a number from itself | 53 |
| 11 | Proof by Induction | Practice: basic induction | 53 |
| 12 | Proof by Induction | Practice: doubling a number | 53 |
| 13 | Proof by Induction | Practice: equality and parity | 53 |
| 14 | Proofs Within Proofs | Prove a local fact in place | 53 |
| 15 | Proofs Within Proofs | Understand the two subgoals | 3 |
| 16 | Proofs Within Proofs | A rewrite can hit the wrong sum | 53 |
| 17 | Proofs Within Proofs | Target the intended inner sum | 53 |
| 18 | Formal vs. Informal Proof | A proof is an act of communication | 3 |
| 19 | Formal vs. Informal Proof | A compact script hides proof state | 53 |
| 20 | Formal vs. Informal Proof | Make the two cases visible | 53 |
| 21 | Formal vs. Informal Proof | Explain the mathematical argument | 53 |
| 22 | Formal vs. Informal Proof | Practice explaining proofs to humans | 3 |
| 23 | More Exercises | Shuffle addition before multiplication | 53 |
| 24 | More Exercises | Predict a method before writing tactics | 3 |
| 25 | More Exercises | Practice: comparisons and booleans | 53 |
| 26 | More Exercises | Practice: arithmetic and boolean logic | 53 |
| 27 | Nat to Bin and Back to Nat | Restore the binary representation | 53 |
| 28 | Nat to Bin and Back to Nat | Increment commutes with conversion | 53 |
| 29 | Nat to Bin and Back to Nat | Convert natural numbers to binary | 53 |
| 30 | Nat to Bin and Back to Nat | Let program structure guide the proof | 3 |
| 31 | Bin to Nat and Back to Bin (Advanced) | The reverse round trip fails | 53 |
| 32 | Bin to Nat and Back to Bin (Advanced) | Prepare doubling lemmas | 53 |
| 33 | Bin to Nat and Back to Bin (Advanced) | Check zero and increment compatibility | 53 |
| 34 | Bin to Nat and Back to Bin (Advanced) | Choose one simplest representation | 3 |
| 35 | Bin to Nat and Back to Bin (Advanced) | Define and check normalization | 53 |
| 36 | Bin to Nat and Back to Bin (Advanced) | Prove the corrected round trip | 53 |

## Source coverage

- Slide 1: Induction.html: all h1.section headings.
- Slide 2: Induction.v: Separate Compilation, import and logical path.
- Slide 3: Induction.v: Separate Compilation, command-line build.
- Slide 4: Induction.v: Separate Compilation, IDE choices and troubleshooting.
- Slide 5: Induction.v: add_0_r_firsttry.
- Slide 6: Induction.v: add_0_r_secondtry and following explanation.
- Slide 7: Induction.v: principle of induction over natural numbers.
- Slide 8: Induction.v: add_0_r.
- Slide 9: Induction.v: explanation following add_0_r.
- Slide 10: Induction.v: minus_n_n.
- Slide 11: Induction.v: basic_induction.
- Slide 12: Induction.v: double_plus.
- Slide 13: Induction.v: eqb_refl and even_S.
- Slide 14: Induction.v: mult_0_plus'.
- Slide 15: Induction.v: explanation of replace.
- Slide 16: Induction.v: plus_rearrange_firsttry.
- Slide 17: Induction.v: plus_rearrange.
- Slide 18: Induction.v: Formal vs. Informal Proof, opening discussion.
- Slide 19: Induction.v: add_assoc'.
- Slide 20: Induction.v: add_assoc''.
- Slide 21: Induction.v: informal proof of add_assoc.
- Slide 22: Induction.v: add_comm_informal and eqb_refl_informal.
- Slide 23: Induction.v: mul_comm exercise.
- Slide 24: Induction.v: more_exercises, planning instructions.
- Slide 25: Induction.v: leb_refl, zero_neqb_S, andb_false_r, S_neqb_0.
- Slide 26: Induction.v: mult_1_l, all3_spec, mult_plus_distr_r, mult_assoc.
- Slide 27: Induction.v: Nat to Bin and Back to Nat, declarations and setup.
- Slide 28: Induction.v: binary_commute and bin_to_nat_pres_incr.
- Slide 29: Induction.v: nat_bin_nat.
- Slide 30: Induction.v: nat_bin_nat, explanatory hint.
- Slide 31: Induction.v: bin_nat_bin_fails and explanation of equivalent bin values.
- Slide 32: Induction.v: double_bin, double_incr.
- Slide 33: Induction.v: double_bin_zero, double_incr_bin, failure explanation prompt.
- Slide 34: Induction.v: normalization rationale and bin_nat_bin exercise constraints.
- Slide 35: Induction.v: normalize and examples prompt.
- Slide 36: Induction.v: bin_nat_bin and final proof hints.

## Export gate

The user continued with an explicit filename and destination. Export completed and read-back validation passed. Final delivery: `../course-rocq/induction.pptx`.
