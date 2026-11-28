# Induction content review

This is the complete draft slide content. Code blocks labeled with theorem names and types only are exercise statements, not executable Rocq declarations. Exercise holes remain unfilled.

## Slide 1: Induction

Focus: Chapter outline.

Induction: Proof by Induction

• Separate Compilation

• Proof by Induction

• Proofs Within Proofs

• Formal vs. Informal Proof

• More Exercises

• Binary numbers

• Nat to Bin and Back to Nat
• Bin to Nat and Back to Bin (Advanced)

• From recursive programs to proofs.

• Follow the seven chapter sections.

## Slide 2: Separate Compilation

Focus: Import the previous chapter.

Separate Compilation

• Reuse the definitions from Basics.
• Require loads compiled libraries.

• Import the previous chapter

```text
From LF Require Export Basics.

(* _CoqProject *)
-Q . LF
```

• Basics.v → Basics.vo
• .vo is compiled code.

## Slide 3: Separate Compilation

Focus: Build in dependency order.

Separate Compilation

• Map the current directory to LF.
• Prefer make for dependencies.

• Build in dependency order

```text
rocq makefile -f _CoqProject *.v -o Makefile
make Basics.vo
make

# Direct compilation alternative
rocq compile -Q . LF Basics.v
rocq compile -Q . LF Induction.v
```

• Regenerate Makefile when
  source files change.

## Slide 4: Separate Compilation

Focus: Compile from an IDE and diagnose failures.

Separate Compilation

• IDE compilation

• Proof General: compile before Require.
• CoqIDE: Compile Buffer.

• VSCode terminal

• Use make with the supplied project setup.

• Rebuild stale dependents

• Recompile Induction after changing Basics.

• Check rocq is on PATH.

• Use Print LoadPath. and check IDE/compiler versions.

## Slide 5: Proof by Induction

Focus: Why simplification gets stuck.

Proof by Induction

• Addition inspects its first argument.
• An unknown n blocks the match.

• Why simplification gets stuck

```text
Theorem add_0_r_firsttry :
  forall n : nat, n + 0 = n.
Proof.
  intros n.
  simpl. (* no progress *)
Abort.
```

• 0 + n reduces.
• n + 0 needs reasoning.

## Slide 6: Proof by Induction

Focus: Why destruct is insufficient.

Proof by Induction

• The zero case closes immediately.
• The successor case has a smaller unknown.

• Why destruct is insufficient

```text
Theorem add_0_r_secondtry :
  forall n : nat, n + 0 = n.
Proof.
  intros n. destruct n as [| n'] eqn:E.
  - reflexivity.
  - simpl. (* still stuck *)
Abort.
```

• Repeated case splits cannot
  cover every natural number.

## Slide 7: Proof by Induction

Focus: The induction principle.

Proof by Induction

• Base case

• Establish P(0).

• Inductive step

• Assume P(n') to establish P(S n').

• General conclusion

• P holds for every natural number.

• induction creates both obligations.

• The induction hypothesis supplies the missing fact.

## Slide 8: Proof by Induction

Focus: Prove right identity for addition.

Proof by Induction

• Induct on the recursive argument n.
• Rewrite with the induction hypothesis.

• Prove right identity for addition

```text
Theorem add_0_r :
  forall n : nat, n + 0 = n.
Proof.
  intros n. induction n as [| n' IHn'].
  - reflexivity.
  - simpl. rewrite -> IHn'.
    reflexivity.
Qed.
```

• IHn' : n' + 0 = n'
• The step reduces to it.

## Slide 9: Proof by Induction

Focus: Read the generated proof state.

Proof by Induction

• Name both branches

• [| n' IHn'] names the predecessor and its hypothesis.

• Zero branch

• The goal 0 + 0 = 0 closes by reflexivity.

• Successor branch

• S (n' + 0) = S n' follows by rewriting IHn'.

• Prefer explicit, stable names.

• induction can introduce quantified variables itself.

## Slide 10: Proof by Induction

Focus: Subtract a number from itself.

Proof by Induction

• Subtraction recurses on constructors.
• Its smaller case is the induction hypothesis.

• Subtract a number from itself

```text
Theorem minus_n_n : forall n,
  minus n n = 0.
Proof.
  intros n. induction n as [| n' IHn'].
  - simpl. reflexivity.
  - simpl. rewrite -> IHn'.
    reflexivity.
Qed.
```

• Match proof recursion
  to program recursion.

## Slide 11: Proof by Induction

Focus: Practice: basic induction.

Proof by Induction

• Prove these properties by induction.
• Reuse previously proved results.

• Practice: basic induction

```text
mul_0_r : forall n : nat, n * 0 = 0

plus_n_Sm : forall n m : nat,
  S (n + m) = n + S m

add_comm : forall n m : nat,
  n + m = m + n

add_assoc : forall n m p : nat,
  n + (m + p) = (n + m) + p
```

• Exercise: basic_induction
• Statements; proofs to do.

## Slide 12: Proof by Induction

Focus: Practice: doubling a number.

Proof by Induction

• double adds two successors at each step.
• Relate its recursion to addition.

• Practice: doubling a number

```text
Fixpoint double (n : nat) :=
  match n with
  | O => O
  | S n' => S (S (double n'))
  end.

Lemma double_plus :
  forall n, double n = n + n.
Proof. (* exercise *) Admitted.
```

• Exercise: double_plus
• Choose a useful induction.

## Slide 13: Proof by Induction

Focus: Practice: equality and parity.

Proof by Induction

• eqb_refl connects =? to boolean equality.
• even recurses by two; induction advances by one.

• Practice: equality and parity

```text
Theorem eqb_refl : forall n : nat,
  (n =? n) = true.
Proof. (* exercise *) Admitted.

Theorem even_S : forall n : nat,
  even (S n) = negb (even n).
Proof. (* optional *) Admitted.
```

• even_S gives a one-step
  characterization of parity.

## Slide 14: Proofs Within Proofs

Focus: Prove a local fact in place.

Proofs Within Proofs

• Small helper facts need no global name.
• replace changes a chosen expression.

• Prove a local fact in place

```text
Theorem mult_0_plus' : forall n m : nat,
  (n + 0 + 0) * m = n * m.
Proof.
  intros n m.
  replace (n + 0 + 0) with n.
  - reflexivity.
  - rewrite add_comm. simpl.
    rewrite add_comm. reflexivity.
Qed.
```

• Main goal: n * m = n * m
• Then justify the replacement.

## Slide 15: Proofs Within Proofs

Focus: Understand the two subgoals.

Proofs Within Proofs

• replace e1 with e2

• Select the exact expression to change.

• First: finish the main goal

• Continue with e2 substituted for e1.

• Second: justify the change

• Prove the equality required by replace.

• A small proof stays local.

• Bullets keep the two obligations separate.

## Slide 16: Proofs Within Proofs

Focus: A rewrite can hit the wrong sum.

Proofs Within Proofs

• Only the first inner sum should change.
• Unrestricted rewrite selects an outer match.

• A rewrite can hit the wrong sum

```text
Theorem plus_rearrange_firsttry :
  forall n m p q : nat,
  (n + m) + (p + q) =
  (m + n) + (p + q).
Proof.
  intros n m p q.
  rewrite add_comm.
Abort.
```

• Swapping the outer sum
  does not finish the goal.

## Slide 17: Proofs Within Proofs

Focus: Target the intended inner sum.

Proofs Within Proofs

• Replace n + m with m + n explicitly.
• Use add_comm to prove the local obligation.

• Target the intended inner sum

```text
Theorem plus_rearrange :
  forall n m p q : nat,
  (n + m) + (p + q) =
  (m + n) + (p + q).
Proof.
  intros n m p q.
  replace (n + m) with (m + n).
  - reflexivity.
  - rewrite add_comm. reflexivity.
Qed.
```

• Exact expression selection
  makes the rewrite predictable.

## Slide 18: Formal vs. Informal Proof

Focus: A proof is an act of communication.

Formal vs. Informal Proof

• Formal proof

• Give Rocq a mechanically checkable derivation.

• Informal proof

• Give a human reader a convincing argument.

• Detail depends on the reader

• Shared conventions make mathematical prose reliable.

• Formal proofs ensure precise checking.

• Informal proofs explain the main ideas efficiently.

## Slide 19: Formal vs. Informal Proof

Focus: A compact script hides proof state.

Formal vs. Informal Proof

• Rocq accepts a short tactic sequence.
• Readers must reconstruct its context and goals.

• A compact script hides proof state

```text
Theorem add_assoc' : forall n m p : nat,
  n + (m + p) = (n + m) + p.
Proof.
  intros n m p.
  induction n as [| n' IHn'].
  reflexivity.
  simpl. rewrite IHn'. reflexivity.
Qed.
```

• Tactics specify actions.
• Goals remain implicit.

## Slide 20: Formal vs. Informal Proof

Focus: Make the two cases visible.

Formal vs. Informal Proof

• Comments and bullets reveal the structure.
• A human still needs to infer each proof state.

• Make the two cases visible

```text
Theorem add_assoc'' : forall n m p : nat,
  n + (m + p) = (n + m) + p.
Proof.
  intros n m p.
  induction n as [| n' IHn'].
  - (* n = 0 *) reflexivity.
  - (* n = S n' *)
    simpl. rewrite IHn'. reflexivity.
Qed.
```

• Same logical structure.
• More visible organization.

## Slide 21: Formal vs. Informal Proof

Focus: Explain the mathematical argument.

Formal vs. Informal Proof

• Induct on n and state the current goal.
• Show where the induction hypothesis applies.

• Explain the mathematical argument

```text
Base: 0 + (m + p) = (0 + m) + p
IH: n' + (m + p) = (n' + m) + p
Step: (S n') + (m + p)
       = ((S n') + m) + p
By the definition of +, show
  S (n' + (m + p))
  = S ((n' + m) + p).
This follows from the IH.
```

• Informal prose makes
  intermediate states explicit.

## Slide 22: Formal vs. Informal Proof

Focus: Practice explaining proofs to humans.

Formal vs. Informal Proof

• add_comm_informal

• Explain why addition is commutative.

• eqb_refl_informal

• Explain why (n =? n) = true for every n.

• Follow the mathematical structure

• State the base case, hypothesis, and successor goal.

• Both exercises are optional.

• Explain the argument rather than translating tactic names.

## Slide 23: More Exercises

Focus: Shuffle addition before multiplication.

More Exercises

• Use replace to rearrange the inner sums.
• This first exercise needs no induction.

• Shuffle addition before multiplication

```text
Theorem add_shuffle3 :
  forall n m p : nat,
  n + (m + p) = m + (n + p).
Proof. (* exercise *) Admitted.

Theorem mul_comm : forall m n : nat,
  m * n = n * m.
Proof. (* exercise *) Admitted.
```

• For mul_comm, seek a helper.
• Hint: inspect n * (1 + k).

## Slide 24: More Exercises

Focus: Predict a method before writing tactics.

More Exercises

• Simplification and rewriting

• Check whether definitions and known equalities suffice.

• Case analysis

• Use destruct when constructor cases settle the goal.

• Induction

• Seek a hypothesis for a recursively smaller input.

• Write down your prediction first.

• Then prove the statement and compare with the prediction.

## Slide 25: More Exercises

Focus: Practice: comparisons and booleans.

More Exercises

• Predict the method for each statement.
• These belong to the optional exercise set.

• Practice: comparisons and booleans

```text
leb_refl : forall n : nat,
  (n <=? n) = true
zero_neqb_S : forall n : nat,
  0 =? S n = false
andb_false_r : forall b : bool,
  andb b false = false
S_neqb_0 : forall n : nat,
  S n =? 0 = false
```

• Try a method deliberately.
• Explain why it fits.

## Slide 26: More Exercises

Focus: Practice: arithmetic and boolean logic.

More Exercises

• Separate computation from recursive reasoning.
• Build helper results when a proof needs them.

• Practice: arithmetic and boolean logic

```text
mult_1_l : forall n : nat, 1 * n = n
all3_spec : forall b c : bool,
  orb (andb b c)
    (orb (negb b) (negb c)) = true
mult_plus_distr_r : forall n m p : nat,
  (n + m) * p = n * p + m * p
mult_assoc : forall n m p : nat,
  n * (m * p) = (n * m) * p
```

• Optional more_exercises
• Preserve the statements.

## Slide 27: Nat to Bin and Back to Nat

Focus: Restore the binary representation.

Nat to Bin and Back to Nat

• Reuse incr and bin_to_nat from Basics.
• Tests checked examples; now prove general behavior.

• Restore the binary representation

```text
Inductive bin : Type :=
  | Z
  | B0 (n : bin)
  | B1 (n : bin).

(* Restore your earlier definitions: *)
Fixpoint incr (m : bin) : bin.
Admitted.
Fixpoint bin_to_nat (m : bin) : nat.
Admitted.
```

• Z: zero; B0: twice;
  B1: twice plus one.

## Slide 28: Nat to Bin and Back to Nat

Focus: Increment commutes with conversion.

Nat to Bin and Back to Nat

• Increment then convert, or convert then add one.
• Both paths should produce the same natural number.

• Increment commutes with conversion

```text
      bin ------- incr -------> bin
       |                         |
  bin_to_nat                bin_to_nat
       |                         |
       v                         v
      nat -------- S ----------> nat

bin_to_nat_pres_incr : forall b : bin,
  bin_to_nat (incr b) =
  1 + bin_to_nat b
```

• Exercise: binary_commute
• Revise definitions if useful.

## Slide 29: Nat to Bin and Back to Nat

Focus: Convert natural numbers to binary.

Nat to Bin and Back to Nat

• Build a binary converter for unary inputs.
• Keep the recursion simple for later induction.

• Convert natural numbers to binary

```text
Fixpoint nat_to_bin (n : nat) : bin
  (* supply the definition *).
Admitted.

Theorem nat_bin_nat : forall n,
  bin_to_nat (nat_to_bin n) = n.
Proof. (* exercise *) Admitted.
```

• Natural → binary → natural
  should preserve the input.

## Slide 30: Nat to Bin and Back to Nat

Focus: Let program structure guide the proof.

Nat to Bin and Back to Nat

• Induct on the input natural

• Match the proof cases to the converter recursion.

• Reuse the increment theorem

• bin_to_nat_pres_incr connects increment and conversion.

• Revisit an awkward definition

• Complicated recursion can make induction harder.

• A test covers one chosen input.

• The theorem establishes the round trip for every n.

## Slide 31: Bin to Nat and Back to Bin (Advanced)

Focus: The reverse round trip fails.

Bin to Nat and Back to Bin (Advanced)

• Different bin values may denote the same number.
• Conversion need not recover the original syntax.

• The reverse round trip fails

```text
Theorem bin_nat_bin_fails : forall b,
  nat_to_bin (bin_to_nat b) = b.
Abort.
```

• Equivalent representations
  motivate normalization.

## Slide 32: Bin to Nat and Back to Bin (Advanced)

Focus: Prepare doubling lemmas.

Bin to Nat and Back to Bin (Advanced)

• Doubling links binary bits to unary arithmetic.
• First establish the unary successor property.

• Prepare doubling lemmas

```text
Lemma double_incr : forall n : nat,
  double (S n) = S (S (double n)).
Proof. (* exercise *) Admitted.

Definition double_bin (b : bin) : bin
  (* supply the definition *).
Admitted.
```

• Exercise: double_bin
• Keep zero canonical.

## Slide 33: Bin to Nat and Back to Bin (Advanced)

Focus: Check zero and increment compatibility.

Bin to Nat and Back to Bin (Advanced)

• A correct binary doubler must preserve Z.
• Relate doubling after incr to two increments.

• Check zero and increment compatibility

```text
Example double_bin_zero :
  double_bin Z = Z.
Proof. (* exercise *) Admitted.

Lemma double_incr_bin : forall b,
  double_bin (incr b) =
  incr (incr (double_bin b)).
Proof. (* exercise *) Admitted.
```

• Think about equivalent
  encodings of zero.

## Slide 34: Bin to Nat and Back to Bin (Advanced)

Focus: Choose one simplest representation.

Bin to Nat and Back to Bin (Advanced)

• Explain the failed theorem

• Record why equivalent encodings need not be identical.

• Introduce normalize

• Select the simplest bin for the represented number.

• Traverse each bit once

• Recurse to the end without looking ahead.

• Use double_bin in normalize.

• Do not implement it through bin_to_nat or nat_to_bin.

## Slide 35: Bin to Nat and Back to Bin (Advanced)

Focus: Define and check normalization.

Bin to Nat and Back to Bin (Advanced)

• Keep the definition simple for the main proof.
• Check intended behavior with Example proofs.

• Define and check normalization

```text
Fixpoint normalize (b : bin) : bin
  (* use double_bin; visit each bit once *).
Admitted.

(* Add your own Example proofs here. *)
```

• Advanced exercise: bin_nat_bin
• Test before proving.

## Slide 36: Bin to Nat and Back to Bin (Advanced)

Focus: Prove the corrected round trip.

Bin to Nat and Back to Bin (Advanced)

• Recover the normalized representation.
• Let stuck proof cases reveal missing helper lemmas.

• Prove the corrected round trip

```text
Theorem bin_nat_bin : forall b,
  nat_to_bin (bin_to_nat b) = normalize b.
Proof. (* advanced exercise *) Admitted.
```

• B0 and B1 need helpers.
• Reuse double_incr_bin.

## Validation notes

Native text normalization must clear inherited soft breaks when applying the filled code. Preserve all source font sizes and colors. Recheck line spacing and the dark code-panel contrast during final visual validation.

The capacity checker flags code paragraph count because a line-broken proof replaces a source slot with two paragraphs. These are advisory layout warnings, not missing slots or unsupported edits. Repeated explanation and proof layouts deliberately match the recurring teaching structure.
