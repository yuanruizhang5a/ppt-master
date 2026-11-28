# induction

- Source: `induction.pptx`
- Total slides: 36

## Slide 1

Induction: Proof by Induction

Separate Compilation

Proof by Induction

Proofs Within Proofs

Formal vs. Informal Proof

More Exercises

Nat to Bin and Back to Nat

Bin to Nat and Back to Bin (Advanced)

From recursive programs to proofs.

Follow the seven chapter sections.

Induction.v · 1–3 01 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide1.xml]

### Speaker Notes

- Chapter outline
- Source: Induction.v, lines 1–3
- (** * Induction: Proof by Induction *)
- (* ################################################################# *)

## Slide 2

Separate Compilation

Import the previous chapter

- Reuse the definitions from Basics.
- Require loads compiled libraries.

- From LF Require Export Basics.
- (* _CoqProject *)
- -Q . LF

- Basics.v → Basics.vo
- .vo is compiled code.

Induction.v · 4–30 02 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide2.xml]

### Speaker Notes

- Import the previous chapter
- Source: Induction.v, lines 4–30
- (** * Separate Compilation *)
- (** Before getting started on this chapter, we need to import
- all of our definitions from the previous chapter: *)
- From LF Require Export Basics.
- (** For this [Require] command to work, Rocq needs to be able to
- find a compiled version of the previous chapter ([Basics.v]).
- This compiled version, called [Basics.vo], is analogous to the
- [.class] files compiled from [.java] source files and the [.o]
- files compiled from [.c] files.
- To compile [Basics.v] and obtain [Basics.vo], first make sure that
- the files [Basics.v], [Induction.v], and [_CoqProject] are in
- the current directory.
- The [_CoqProject] file should contain just the following line:
- -Q . LF
- This maps the current directory ("[.]", which contains [Basics.v],
- [Induction.v], etc.) to the prefix (or "logical directory")
- "[LF]". Proof General, CoqIDE, and VSCoq read [_CoqProject]
- automatically, to find out to where to look for the file
- [Basics.vo] corresponding to the library [LF.Basics].

## Slide 3

Separate Compilation

Build in dependency order

- Map the current directory to LF.
- Prefer make for dependencies.

- rocq makefile -f _CoqProject *.v -o Makefile
- make Basics.vo
- make
- # Direct compilation alternative
- rocq compile -Q . LF Basics.v
- rocq compile -Q . LF Induction.v

- Regenerate Makefile when
- source files change.

Induction.v · 49–92 03 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide3.xml]

### Speaker Notes

- Build in dependency order
- Source: Induction.v, lines 49–92
- To compile [Basics.v] from the command line...
- • First, generate a [Makefile] using the [rocq makefile] utility,
- which comes installed with Rocq. (If you obtained the whole volume as
- a single archive, a [Makefile] should already exist and you can
- skip this step.)
- rocq makefile -f _CoqProject *.v -o Makefile
- You should rerun that command whenever you add or remove
- Rocq files in this directory.
- • Now you can compile [Basics.v] by running [make] with the
- corresponding [.vo] file as a target:
- make Basics.vo
- All files in the directory can be compiled by giving no
- arguments:
- make
- • Under the hood, [make] uses the Rocq compiler, [rocq compile]. You can
- also run [rocq compile] directly:
- rocq compile -Q . LF Basics.v
- • Since [make] also calculates dependencies between source files
- to compile them in the right order, [make] should generally be
- preferred over running [rocq compile] explicitly. But as a last (but
- not terrible) resort, you can simply compile each file manually
- as you go. For example, before starting work on the present
- chapter, you would need to run the following command:
- rocq compile -Q . LF Basics.v
- Then, once you've finished this chapter, you'd do
- rocq compile -Q . LF Induction.v
- to get ready to work on the next one. If you ever remove the
- .vo files, you'd need to give both commands again (in that
- order).

## Slide 4

Separate Compilation

Compile from an IDE and diagnose failures

IDE compilation

  - Proof General: compile before Require.
  - CoqIDE: Compile Buffer.

VSCode terminal

  - Use make with the supplied project setup.

Rebuild stale dependents

  - Recompile Induction after changing Basics.

Check rocq is on PATH.

Use Print LoadPath. and check IDE/compiler versions.

Induction.v · 31–48, 93–139 04 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide4.xml]

### Speaker Notes

- Compile from an IDE and diagnose failures
- Source: Induction.v, lines 31–48, 93–139
- Once the files are in place, there are various ways to build
- [Basics.vo] from an IDE, or you can build it from the command
- line. From an IDE...
- • In Proof General: The compilation can be made to happen
- automatically when you submit the [Require] line above to PG, by
- setting the emacs variable [coq-compile-before-require] to [t].
- This can also be found in the menu: "Coq" > "Auto Compilation" >
- "Compile Before Require".
- • In CoqIDE: One thing you can do on all platforms is open
- [Basics.v]; then, in the "Compile" menu, click on "Compile Buffer".
- • For VSCode users, open the terminal pane at the bottom and then
- follow the command line instructions below. (If you downloaded
- the project setup .tgz file, just doing `make` should build all
- the code.)
- Troubleshooting:
- • For many of the alternatives above you need to make sure that
- the [rocq] executable is in your [PATH].
- • If you get complaints about missing identifiers, it may be
- because the "load path" for Rocq is not set up correctly. The
- [Print LoadPath.] command may be helpful in sorting out such
- issues.
- • When trying to compile a later chapter, if you see a message like
- Compiled library Induction makes inconsistent assumptions over
- library Basics
- a common reason is that the library [Basics] was modified and
- recompiled without also recompiling [Induction] which depends
- on it. Recompile [Induction], or everything if too many files
- are affected (for instance by running [make] and if even this
- doesn't work then [make clean; make]).
- • If you get complaints about missing identifiers later in this
- file it may be because the "load path" for Rocq is not set up
- correctly. The [Print LoadPath.] command may be helpful in
- sorting out such issues.
- In particular, if you see a message like
- Compiled library Foo makes inconsistent assumptions over
- library Bar
- check whether you have multiple installations of Rocq on your
- machine. It may be that commands (like [rocq compile]) that you execute
- in a terminal window are getting a different version of Rocq than
- commands executed by Proof General or CoqIDE.
- • One more tip for CoqIDE users: If you see messages like [Error:
- Unable to locate library Basics], a likely reason is
- inconsistencies between compiling things _within CoqIDE_ vs _using
- [rocq] from the command line_. This typically happens when there
- are two incompatible versions of Rocq installed on your
- system (one associated with CoqIDE, and one associated with [rocq]
- from the terminal). The workaround for this situation is
- compiling using CoqIDE only (i.e. choosing "make" from the menu),
- and avoiding using [rocq] directly at all. *)
- (* ################################################################# *)

## Slide 5

Proof by Induction

Why simplification gets stuck

- Addition inspects its first argument.
- An unknown n blocks the match.

- Theorem add_0_r_firsttry :
- forall n : nat, n + 0 = n.
- Proof.
- intros n.
- simpl. (* no progress *)
- Abort.

- 0 + n reduces.
- n + 0 needs reasoning.

Induction.v · 140–158 05 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide5.xml]

### Speaker Notes

- Why simplification gets stuck
- Source: Induction.v, lines 140–158
- (** * Proof by Induction *)
- (** We can prove that [0] is a neutral element for [+] on the _left_
- using just [reflexivity]. But the proof that it is also a neutral
- element on the _right_ ... *)
- Theorem add_0_r_firsttry : forall n:nat,
- n + 0 = n.
- (** ... can't be done in the same simple way. Just applying
- [reflexivity] doesn't work, since the [n] in [n + 0] is an arbitrary
- unknown number, so the [match] in the definition of [+] can't be
- simplified. *)
- Proof.
- intros n.
- simpl. (* Does nothing! *)
- Abort.

## Slide 6

Proof by Induction

Why destruct is insufficient

- The zero case closes immediately.
- The successor case has a smaller unknown.

- Theorem add_0_r_secondtry :
- forall n : nat, n + 0 = n.
- Proof.
- intros n. destruct n as [| n'] eqn:E.
- - reflexivity.
- - simpl. (* still stuck *)
- Abort.

- Repeated case splits cannot
- cover every natural number.

Induction.v · 159–177 06 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide6.xml]

### Speaker Notes

- Why destruct is insufficient
- Source: Induction.v, lines 159–177
- (** And reasoning by cases using [destruct n] doesn't get us much
- further: the branch of the case analysis where we assume [n = 0]
- goes through just fine, but in the branch where [n = S n'] for
- some [n'] we get stuck in exactly the same way. *)
- Theorem add_0_r_secondtry : forall n:nat,
- n + 0 = n.
- Proof.
- intros n. destruct n as [| n'] eqn:E.
- • (* n = 0 *)
- reflexivity. (* so far so good... *)
- • (* n = S n' *)
- simpl. (* ...but here we are stuck again *)
- Abort.
- (** We could use [destruct n'] to get a bit further, but,
- since [n] can be arbitrarily large, we'll never get all the way
- there if we just go on like this. *)

## Slide 7

Proof by Induction

The induction principle

Base case

  - Establish P(0).

Inductive step

  - Assume P(n') to establish P(S n').

General conclusion

  - P holds for every natural number.

induction creates both obligations.

The induction hypothesis supplies the missing fact.

Induction.v · 178–197 07 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide7.xml]

### Speaker Notes

- The induction principle
- Source: Induction.v, lines 178–197
- (** To prove interesting facts about numbers, lists, and other
- inductively defined sets, we often need a more powerful reasoning
- principle: _induction_.
- Recall (from a discrete math course, probably) the _principle of
- induction over natural numbers_: If [P(n)] is some proposition
- involving a natural number [n] and we want to show that [P] holds for
- all numbers [n], we can reason like this:
- • show that [P(O)] holds;
- • show that, for any [n'], if [P(n')] holds, then so does
- [P(S n')];
- • conclude that [P(n)] holds for all [n].
- In Rocq, the steps are the same, except we typically encounter them
- in reverse order: we begin with the goal of proving [P(n)] for all
- [n] and apply the [induction] tactic to break it down into two
- separate subgoals: one where we must show [P(O)] and another where
- we must show [P(n') -> P(S n')]. Here's how this works for the
- theorem at hand... *)

## Slide 8

Proof by Induction

Prove right identity for addition

- Induct on the recursive argument n.
- Rewrite with the induction hypothesis.

- Theorem add_0_r :
- forall n : nat, n + 0 = n.
- Proof.
- intros n. induction n as [| n' IHn'].
- - reflexivity.
- - simpl. rewrite -> IHn'.
- reflexivity.
- Qed.

- IHn' : n' + 0 = n'
- The step reduces to it.

Induction.v · 198–203 08 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide8.xml]

### Speaker Notes

- Prove right identity for addition
- Source: Induction.v, lines 198–203
- Theorem add_0_r : forall n:nat, n + 0 = n.
- Proof.
- intros n. induction n as [| n' IHn'].
- • (* n = 0 *) reflexivity.
- • (* n = S n' *) simpl. rewrite -> IHn'. reflexivity. Qed.

## Slide 9

Proof by Induction

Read the generated proof state

Name both branches

  - [| n' IHn'] names the predecessor and its hypothesis.

Zero branch

  - The goal 0 + 0 = 0 closes by reflexivity.

Successor branch

  - S (n' + 0) = S n' follows by rewriting IHn'.

Prefer explicit, stable names.

induction can introduce quantified variables itself.

Induction.v · 204–222, 233–237 09 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide9.xml]

### Speaker Notes

- Read the generated proof state
- Source: Induction.v, lines 204–222, 233–237
- (** Like [destruct], the [induction] tactic takes an [as...]
- clause that specifies the names of the variables to be introduced
- in the subgoals. Since there are two subgoals, the [as...] clause
- has two parts, separated by a vertical bar, [|]. (Strictly
- speaking, we can omit the [as...] clause and Rocq will choose names
- for us. In practice, this is a bad practice, as Rocq's automatic
- choices tend to be confusing.)
- In the first subgoal, [n] is replaced by [0]. No new variables
- are introduced (so the first part of the [as...] is empty), and
- the goal becomes [0 = 0 + 0], which follows easily by simplification.
- In the second subgoal, [n] is replaced by [S n'], and the
- assumption [n' + 0 = n'] is added to the context with the name
- [IHn'] (i.e., the Induction Hypothesis for [n']). These two names
- are specified in the second part of the [as...] clause. The goal
- in this case becomes [S n' = (S n') + 0], which simplifies to
- [S n' = S (n' + 0)], which in turn follows from [IHn']. *)
- (** (The use of the [intros] tactic in these proofs is actually
- redundant. When applied to a goal that contains quantified
- variables, the [induction] tactic will automatically move them
- into the context as needed.) *)

## Slide 10

Proof by Induction

Subtract a number from itself

- Subtraction recurses on constructors.
- Its smaller case is the induction hypothesis.

- Theorem minus_n_n : forall n,
- minus n n = 0.
- Proof.
- intros n. induction n as [| n' IHn'].
- - simpl. reflexivity.
- - simpl. rewrite -> IHn'.
- reflexivity.
- Qed.

- Match proof recursion
- to program recursion.

Induction.v · 223–232 10 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide10.xml]

### Speaker Notes

- Subtract a number from itself
- Source: Induction.v, lines 223–232
- Theorem minus_n_n : forall n,
- minus n n = 0.
- Proof.
- (* WORKED IN CLASS *)
- intros n. induction n as [| n' IHn'].
- • (* n = 0 *)
- simpl. reflexivity.
- • (* n = S n' *)
- simpl. rewrite -> IHn'. reflexivity. Qed.

## Slide 11

Proof by Induction

Practice: basic induction

- Prove these properties by induction.
- Reuse previously proved results.

- mul_0_r : forall n : nat, n * 0 = 0
- plus_n_Sm : forall n m : nat,
- S (n + m) = n + S m
- add_comm : forall n m : nat,
- n + m = m + n
- add_assoc : forall n m p : nat,
- n + (m + p) = (n + m) + p

- Exercise: basic_induction
- Statements; proofs to do.

Induction.v · 238–263 11 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide11.xml]

### Speaker Notes

- Practice: basic induction
- Source: Induction.v, lines 238–263
- ( ** Exercise: 2 stars, standard, especially useful (basic_induction)
- Prove the following using induction. You might need previously
- proven results. *)
- Theorem mul_0_r : forall n:nat,
- n * 0 = 0.
- Proof.
- (* FILL IN HERE *) Admitted.
- Theorem plus_n_Sm : forall n m : nat,
- S (n + m) = n + (S m).
- Proof.
- (* FILL IN HERE *) Admitted.
- Theorem add_comm : forall n m : nat,
- n + m = m + n.
- Proof.
- (* FILL IN HERE *) Admitted.
- Theorem add_assoc : forall n m p : nat,
- n + (m + p) = (n + m) + p.
- Proof.
- (* FILL IN HERE *) Admitted.
- (** [] *)

## Slide 12

Proof by Induction

Practice: doubling a number

- double adds two successors at each step.
- Relate its recursion to addition.

- Fixpoint double (n : nat) :=
- match n with
- | O => O
- | S n' => S (S (double n'))
- end.
- Lemma double_plus :
- forall n, double n = n + n.
- Proof. (* exercise *) Admitted.

- Exercise: double_plus
- Choose a useful induction.

Induction.v · 264–280 12 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide12.xml]

### Speaker Notes

- Practice: doubling a number
- Source: Induction.v, lines 264–280
- ( ** Exercise: 2 stars, standard (double_plus)
- Consider the following function, which doubles its argument: *)
- Fixpoint double (n:nat) :=
- match n with
- | O => O
- | S n' => S (S (double n'))
- end.
- (** Use induction to prove this simple fact about [double]: *)
- Lemma double_plus : forall n, double n = n + n .
- Proof.
- (* FILL IN HERE *) Admitted.
- (** [] *)

## Slide 13

Proof by Induction

Practice: equality and parity

- eqb_refl connects =? to boolean equality.
- even recurses by two; induction advances by one.

- Theorem eqb_refl : forall n : nat,
- (n =? n) = true.
- Proof. (* exercise *) Admitted.
- Theorem even_S : forall n : nat,
- even (S n) = negb (even n).
- Proof. (* optional *) Admitted.

- even_S gives a one-step
- characterization of parity.

Induction.v · 281–307 13 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide13.xml]

### Speaker Notes

- Practice: equality and parity
- Source: Induction.v, lines 281–307
- ( ** Exercise: 2 stars, standard (eqb_refl)
- The following theorem relates the computational equality [=?] on
- [nat] with the definitional equality [=] on [bool]. *)
- Theorem eqb_refl : forall n : nat,
- (n =? n) = true.
- Proof.
- (* FILL IN HERE *) Admitted.
- (** [] *)
- ( ** Exercise: 2 stars, standard, optional (even_S)
- One inconvenient aspect of our definition of [even n] is the
- recursive call on [n - 2]. This makes proofs about [even n]
- harder when done by induction on [n], since we may need an
- induction hypothesis about [n - 2]. The following lemma gives an
- alternative characterization of [even (S n)] that works better
- with induction: *)
- Theorem even_S : forall n : nat,
- even (S n) = negb (even n).
- Proof.
- (* FILL IN HERE *) Admitted.
- (** [] *)
- (* ################################################################# *)

## Slide 14

Proofs Within Proofs

Prove a local fact in place

- Small helper facts need no global name.
- replace changes a chosen expression.

- Theorem mult_0_plus' : forall n m : nat,
- (n + 0 + 0) * m = n * m.
- Proof.
- intros n m.
- replace (n + 0 + 0) with n.
- - reflexivity.
- - rewrite add_comm. simpl.
- rewrite add_comm. reflexivity.
- Qed.

- Main goal: n * m = n * m
- Then justify the replacement.

Induction.v · 308–327 14 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide14.xml]

### Speaker Notes

- Prove a local fact in place
- Source: Induction.v, lines 308–327
- (** * Proofs Within Proofs *)
- (** In Rocq, as in informal mathematics, large proofs are often
- broken into a sequence of theorems, with later proofs referring to
- earlier theorems. But sometimes a proof will involve some
- miscellaneous fact that is too trivial and of too little general
- interest to bother giving it its own top-level name. In such
- cases, it is convenient to be able to simply use the required fact
- "in place" and then prove it as a separate step. The [replace]
- tactic allows us to do this. *)
- Theorem mult_0_plus' : forall n m : nat,
- (n + 0 + 0) * m = n * m.
- Proof.
- intros n m.
- replace (n + 0 + 0) with n.
- • reflexivity.
- • rewrite add_comm. simpl. rewrite add_comm. reflexivity.
- Qed.

## Slide 15

Proofs Within Proofs

Understand the two subgoals

replace e1 with e2

  - Select the exact expression to change.

First: finish the main goal

  - Continue with e2 substituted for e1.

Second: justify the change

  - Prove the equality required by replace.

A small proof stays local.

Bullets keep the two obligations separate.

Induction.v · 328–333 15 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide15.xml]

### Speaker Notes

- Understand the two subgoals
- Source: Induction.v, lines 328–333
- (** The tactic [replace e1 with e2] tactic introduces two subgoals.
- The first subgoal is the same as the one at the point where we
- invoke [replace], except that [e1] is replaced by [e2]. The
- second subgoal is the equality [e1 = e2] itself. *)

## Slide 16

Proofs Within Proofs

A rewrite can hit the wrong sum

- Only the first inner sum should change.
- Unrestricted rewrite selects an outer match.

- Theorem plus_rearrange_firsttry :
- forall n m p q : nat,
- (n + m) + (p + q) =
- (m + n) + (p + q).
- Proof.
- intros n m p q.
- rewrite add_comm.
- Abort.

- Swapping the outer sum
- does not finish the goal.

Induction.v · 334–353 16 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide16.xml]

### Speaker Notes

- A rewrite can hit the wrong sum
- Source: Induction.v, lines 334–353
- (** As another example, suppose we want to prove that [(n + m)
- + (p + q) = (m + n) + (p + q)]. The only difference between the
- two sides of the [=] is that the arguments [m] and [n] to the
- first inner [+] are swapped, so it seems we should be able to use
- the commutativity of addition ([add_comm]) to rewrite one into the
- other. However, the [rewrite] tactic is not very smart about
- _where_ it applies the rewrite. There are three uses of [+] here,
- and it turns out that doing [rewrite -> add_comm] will affect only
- the _outer_ one... *)
- Theorem plus_rearrange_firsttry : forall n m p q : nat,
- (n + m) + (p + q) = (m + n) + (p + q).
- Proof.
- intros n m p q.
- (* We just need to swap (n + m) for (m + n)... seems
- like add_comm should do the trick! *)
- rewrite add_comm.
- (* Doesn't work... Rocq rewrites the wrong plus! :-( *)
- Abort.

## Slide 17

Proofs Within Proofs

Target the intended inner sum

- Replace n + m with m + n explicitly.
- Use add_comm to prove the local obligation.

- Theorem plus_rearrange :
- forall n m p q : nat,
- (n + m) + (p + q) =
- (m + n) + (p + q).
- Proof.
- intros n m p q.
- replace (n + m) with (m + n).
- - reflexivity.
- - rewrite add_comm. reflexivity.
- Qed.

- Exact expression selection
- makes the rewrite predictable.

Induction.v · 354–367 17 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide17.xml]

### Speaker Notes

- Target the intended inner sum
- Source: Induction.v, lines 354–367
- (** To use [add_comm] at the point where we need it, we can rewrite
- [n + m] to [m + n] using [replace] and then prove [n + m = m + n]
- using [add_comm]. *)
- Theorem plus_rearrange : forall n m p q : nat,
- (n + m) + (p + q) = (m + n) + (p + q).
- Proof.
- intros n m p q.
- replace (n + m) with (m + n).
- • reflexivity.
- • rewrite add_comm. reflexivity.
- Qed.
- (* ################################################################# *)

## Slide 18

Formal vs. Informal Proof

A proof is an act of communication

Formal proof

  - Give Rocq a mechanically checkable derivation.

Informal proof

  - Give a human reader a convincing argument.

Detail depends on the reader

  - Shared conventions make mathematical prose reliable.

Formal proofs ensure precise checking.

Informal proofs explain the main ideas efficiently.

Induction.v · 368–418 18 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide18.xml]

### Speaker Notes

- A proof is an act of communication
- Source: Induction.v, lines 368–418
- (** * Formal vs. Informal Proof *)
- (** "Informal proofs are algorithms; formal proofs are code." *)
- (** What constitutes a successful proof of a mathematical claim?
- The question has challenged philosophers for millennia, but a
- rough and ready answer could be this: A proof of a mathematical
- proposition [P] is a written (or spoken) text that instills in the
- reader or hearer the certainty that [P] is true -- an unassailable
- argument for the truth of [P]. That is, a proof is an act of
- communication.
- Acts of communication may involve different sorts of readers. On
- one hand, the "reader" can be a program like Rocq, in which case
- the "belief" that is instilled is that [P] can be mechanically
- derived from a certain set of formal logical rules, and the proof
- is a recipe that guides the program in checking this fact. Such
- recipes are _formal_ proofs.
- Alternatively, the reader can be a human being, in which case the
- proof will probably be written in English or some other natural
- language and will thus necessarily be _informal_. Here, the
- criteria for success are less clearly specified. A "valid" proof
- is one that makes the reader believe [P]. But the same proof may
- be read by many different readers, some of whom may be convinced
- by a particular way of phrasing the argument, while others may not
- be. Some readers may be particularly pedantic, inexperienced, or
- just plain thick-headed; the only way to convince them will be to
- make the argument in painstaking detail. Other readers, more
- familiar in the area, may find all this detail so overwhelming
- that they lose the overall thread; all they want is to be told the
- main ideas, since it is easier for them to fill in the details for
- themselves than to wade through a written presentation of them.
- Ultimately, there is no universal standard, because there is no
- single way of writing an informal proof that will convince every
- conceivable reader.
- In practice, however, mathematicians have developed a rich set of
- conventions and idioms for writing about complex mathematical
- objects that -- at least within a certain community -- make
- communication fairly reliable. The conventions of this stylized
- form of communication give a reasonably clear standard for judging
- proofs good or bad.
- Because we are using Rocq in this course, we will be working
- heavily with formal proofs. But this doesn't mean we can
- completely forget about informal ones! Formal proofs are useful
- in many ways, but they are _not_ very efficient ways of
- communicating ideas between human beings. *)

## Slide 19

Formal vs. Informal Proof

A compact script hides proof state

- Rocq accepts a short tactic sequence.
- Readers must reconstruct its context and goals.

- Theorem add_assoc' : forall n m p : nat,
- n + (m + p) = (n + m) + p.
- Proof.
- intros n m p.
- induction n as [| n' IHn'].
- reflexivity.
- simpl. rewrite IHn'. reflexivity.
- Qed.

- Tactics specify actions.
- Goals remain implicit.

Induction.v · 419–429 19 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide19.xml]

### Speaker Notes

- A compact script hides proof state
- Source: Induction.v, lines 419–429
- (** For example, here is a proof that addition is associative: *)
- Theorem add_assoc' : forall n m p : nat,
- n + (m + p) = (n + m) + p.
- Proof. intros n m p. induction n as [| n' IHn']. reflexivity.
- simpl. rewrite IHn'. reflexivity. Qed.
- (** Rocq is perfectly happy with this. For a human, however, it
- is difficult to make much sense of it. We can use comments and
- bullets to show the structure a little more clearly... *)

## Slide 20

Formal vs. Informal Proof

Make the two cases visible

- Comments and bullets reveal the structure.
- A human still needs to infer each proof state.

- Theorem add_assoc'' : forall n m p : nat,
- n + (m + p) = (n + m) + p.
- Proof.
- intros n m p.
- induction n as [| n' IHn'].
- - (* n = 0 *) reflexivity.
- - (* n = S n' *)
- simpl. rewrite IHn'. reflexivity.
- Qed.

- Same logical structure.
- More visible organization.

Induction.v · 430–447 20 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide20.xml]

### Speaker Notes

- Make the two cases visible
- Source: Induction.v, lines 430–447
- Theorem add_assoc'' : forall n m p : nat,
- n + (m + p) = (n + m) + p.
- Proof.
- intros n m p. induction n as [| n' IHn'].
- • (* n = 0 *)
- reflexivity.
- • (* n = S n' *)
- simpl. rewrite IHn'. reflexivity. Qed.
- (** ... and if you're used to Rocq you might be able to step
- through the tactics one after the other in your mind and imagine
- the state of the context and goal stack at each point, but if the
- proof were even a little bit more complicated this would be next
- to impossible.
- A (pedantic) mathematician might write the proof something like
- this: *)

## Slide 21

Formal vs. Informal Proof

Explain the mathematical argument

- Induct on n and state the current goal.
- Show where the induction hypothesis applies.

- Base: 0 + (m + p) = (0 + m) + p
- IH: n' + (m + p) = (n' + m) + p
- Step: (S n') + (m + p)
- = ((S n') + m) + p
- By the definition of +, show
- S (n' + (m + p))
- = S ((n' + m) + p).
- This follows from the IH.

- Informal prose makes
- intermediate states explicit.

Induction.v · 448–484 21 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide21.xml]

### Speaker Notes

- Explain the mathematical argument
- Source: Induction.v, lines 448–484
- (** - _Theorem_: For any [n], [m] and [p],
- n + (m + p) = (n + m) + p.
- _Proof_: By induction on [n].
- • First, suppose [n = 0]. We must show that
- 0 + (m + p) = (0 + m) + p.
- This follows directly from the definition of [+].
- • Next, suppose [n = S n'], where
- n' + (m + p) = (n' + m) + p.
- We must now show that
- (S n') + (m + p) = ((S n') + m) + p.
- By the definition of [+], this follows from
- S (n' + (m + p)) = S ((n' + m) + p),
- which is immediate from the induction hypothesis. _Qed_. *)
- (** The overall form of the proof is basically similar, and of
- course this is no accident: Rocq has been designed so that its
- [induction] tactic generates the same sub-goals, in the same
- order, as the bullet points that a mathematician would usually
- write. But there are significant differences of detail: the
- formal proof is much more explicit in some ways (e.g., the use of
- [reflexivity]) but much less explicit in others (in particular,
- the "proof state" at any given point in the Rocq proof is
- completely implicit, whereas the informal proof reminds the reader
- several times where things stand). *)

## Slide 22

Formal vs. Informal Proof

Practice explaining proofs to humans

add_comm_informal

  - Explain why addition is commutative.

eqb_refl_informal

  - Explain why (n =? n) = true for every n.

Follow the mathematical structure

  - State the base case, hypothesis, and successor goal.

Both exercises are optional.

Explain the argument rather than translating tactic names.

Induction.v · 485–513 22 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide22.xml]

### Speaker Notes

- Practice explaining proofs to humans
- Source: Induction.v, lines 485–513
- ( ** Exercise: 2 stars, advanced, optional (add_comm_informal)
- Translate your solution for [add_comm] into an informal proof:
- Theorem: Addition is commutative.
- Proof: (* FILL IN HERE *)
- *)
- (* Do not modify the following line: *)
- Definition manual_grade_for_add_comm_informal : option (nat*string) := None.
- (** [] *)
- ( ** Exercise: 2 stars, standard, optional (eqb_refl_informal)
- Write an informal proof of the following theorem, using the
- informal proof of [add_assoc] as a model. Don't just
- paraphrase the Rocq tactics into English!
- Theorem: [(n =? n) = true] for any [n].
- Proof: (* FILL IN HERE *)
- *)
- (* Do not modify the following line: *)
- Definition manual_grade_for_eqb_refl_informal : option (nat*string) := None.
- (** [] *)
- (* ################################################################# *)

## Slide 23

More Exercises

Shuffle addition before multiplication

- Use replace to rearrange the inner sums.
- This first exercise needs no induction.

- Theorem add_shuffle3 :
- forall n m p : nat,
- n + (m + p) = m + (n + p).
- Proof. (* exercise *) Admitted.
- Theorem mul_comm : forall m n : nat,
- m * n = n * m.
- Proof. (* exercise *) Admitted.

- For mul_comm, seek a helper.
- Hint: inspect n * (1 + k).

Induction.v · 514–535 23 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide23.xml]

### Speaker Notes

- Shuffle addition before multiplication
- Source: Induction.v, lines 514–535
- (** * More Exercises *)
- ( ** Exercise: 3 stars, standard, especially useful (mul_comm)
- Use [replace] to help prove [add_shuffle3]. You don't need to
- use induction yet. *)
- Theorem add_shuffle3 : forall n m p : nat,
- n + (m + p) = m + (n + p).
- Proof.
- (* FILL IN HERE *) Admitted.
- (** Now prove commutativity of multiplication. You will probably want
- to look for (or define and prove) a "helper" theorem to be used in
- the proof of this one. Hint: what is [n * (1 + k)]? *)
- Theorem mul_comm : forall m n : nat,
- m * n = n * m.
- Proof.
- (* FILL IN HERE *) Admitted.
- (** [] *)

## Slide 24

More Exercises

Predict a method before writing tactics

Simplification and rewriting

  - Check whether definitions and known equalities suffice.

Case analysis

  - Use destruct when constructor cases settle the goal.

Induction

  - Seek a hypothesis for a recursively smaller input.

Write down your prediction first.

Then prove the statement and compare with the prediction.

Induction.v · 536–545 24 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide24.xml]

### Speaker Notes

- Predict a method before writing tactics
- Source: Induction.v, lines 536–545
- ( ** Exercise: 3 stars, standard, optional (more_exercises)
- Take a piece of paper. For each of the following theorems, first
- _think_ about whether (a) it can be proved using only
- simplification and rewriting, (b) it also requires case
- analysis ([destruct]), or (c) it also requires induction. Write
- down your prediction. Then fill in the proof. (There is no need
- to turn in your piece of paper; this is just to encourage you to
- reflect before you hack!) *)

## Slide 25

More Exercises

Practice: comparisons and booleans

- Predict the method for each statement.
- These belong to the optional exercise set.

- leb_refl : forall n : nat,
- (n <=? n) = true
- zero_neqb_S : forall n : nat,
- 0 =? S n = false
- andb_false_r : forall b : bool,
- andb b false = false
- S_neqb_0 : forall n : nat,
- S n =? 0 = false

- Try a method deliberately.
- Explain why it fits.

Induction.v · 546–565 25 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide25.xml]

### Speaker Notes

- Practice: comparisons and booleans
- Source: Induction.v, lines 546–565
- Theorem leb_refl : forall n:nat,
- (n <=? n) = true.
- Proof.
- (* FILL IN HERE *) Admitted.
- Theorem zero_neqb_S : forall n:nat,
- 0 =? (S n) = false.
- Proof.
- (* FILL IN HERE *) Admitted.
- Theorem andb_false_r : forall b : bool,
- andb b false = false.
- Proof.
- (* FILL IN HERE *) Admitted.
- Theorem S_neqb_0 : forall n:nat,
- (S n) =? 0 = false.
- Proof.
- (* FILL IN HERE *) Admitted.

## Slide 26

More Exercises

Practice: arithmetic and boolean logic

- Separate computation from recursive reasoning.
- Build helper results when a proof needs them.

- mult_1_l : forall n : nat, 1 * n = n
- all3_spec : forall b c : bool,
- orb (andb b c)
- (orb (negb b) (negb c)) = true
- mult_plus_distr_r : forall n m p : nat,
- (n + m) * p = n * p + m * p
- mult_assoc : forall n m p : nat,
- n * (m * p) = (n * m) * p

- Optional more_exercises
- Preserve the statements.

Induction.v · 566–590 26 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide26.xml]

### Speaker Notes

- Practice: arithmetic and boolean logic
- Source: Induction.v, lines 566–590
- Theorem mult_1_l : forall n:nat, 1 * n = n.
- Proof.
- (* FILL IN HERE *) Admitted.
- Theorem all3_spec : forall b c : bool,
- orb
- (andb b c)
- (orb (negb b)
- (negb c))
- = true.
- Proof.
- (* FILL IN HERE *) Admitted.
- Theorem mult_plus_distr_r : forall n m p : nat,
- (n + m) * p = (n * p) + (m * p).
- Proof.
- (* FILL IN HERE *) Admitted.
- Theorem mult_assoc : forall n m p : nat,
- n * (m * p) = (n * m) * p.
- Proof.
- (* FILL IN HERE *) Admitted.
- (** [] *)
- (* ################################################################# *)

## Slide 27

Nat to Bin and Back to Nat

Restore the binary representation

- Reuse incr and bin_to_nat from Basics.
- Tests checked examples; now prove general behavior.

- Inductive bin : Type :=
- | Z
- | B0 (n : bin)
- | B1 (n : bin).
- (* Restore your earlier definitions: *)
- Fixpoint incr (m : bin) : bin.
- Admitted.
- Fixpoint bin_to_nat (m : bin) : nat.
- Admitted.

- Z: zero; B0: twice;
- B1: twice plus one.

Induction.v · 591–613 27 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide27.xml]

### Speaker Notes

- Restore the binary representation
- Source: Induction.v, lines 591–613
- (** * Nat to Bin and Back to Nat *)
- (** Recall the [bin] type we defined in [Basics]: *)
- Inductive bin : Type :=
- | Z
- | B0 (n : bin)
- | B1 (n : bin)
- .
- (** Before you start working on the next exercise, replace the stub
- definitions of [incr] and [bin_to_nat], below, with your solution
- from [Basics]. That will make it possible for this file to
- be graded on its own. *)
- Fixpoint incr (m:bin) : bin
- (* REPLACE THIS LINE WITH ":= _your_definition_ ." *). Admitted.
- Fixpoint bin_to_nat (m:bin) : nat
- (* REPLACE THIS LINE WITH ":= _your_definition_ ." *). Admitted.
- (** In [Basics], we did some unit testing of [bin_to_nat], but we
- didn't prove its correctness. Now we'll do so. *)

## Slide 28

Nat to Bin and Back to Nat

Increment commutes with conversion

- Increment then convert, or convert then add one.
- Both paths should produce the same natural number.

- bin ------- incr -------> bin
- | |
- bin_to_nat bin_to_nat
- | |
- v v
- nat -------- S ----------> nat
- bin_to_nat_pres_incr : forall b : bin,
- bin_to_nat (incr b) =
- 1 + bin_to_nat b

- Exercise: binary_commute
- Revise definitions if useful.

Induction.v · 614–640 28 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide28.xml]

### Speaker Notes

- Increment commutes with conversion
- Source: Induction.v, lines 614–640
- ( ** Exercise: 3 stars, standard, especially useful (binary_commute)
- Prove that the following diagram commutes:
- incr
- bin ----------------------> bin
- | |
- bin_to_nat | | bin_to_nat
- | |
- v v
- nat ----------------------> nat
- S
- That is, incrementing a binary number and then converting it to
- a (unary) natural number yields the same result as first converting
- it to a natural number and then incrementing.
- If you want to change your previous definitions of [incr] or [bin_to_nat]
- to make the property easier to prove, feel free to do so! *)
- Theorem bin_to_nat_pres_incr : forall b : bin,
- bin_to_nat (incr b) = 1 + bin_to_nat b.
- Proof.
- (* FILL IN HERE *) Admitted.
- (** [] *)

## Slide 29

Nat to Bin and Back to Nat

Convert natural numbers to binary

- Build a binary converter for unary inputs.
- Keep the recursion simple for later induction.

- Fixpoint nat_to_bin (n : nat) : bin
- (* supply the definition *).
- Admitted.
- Theorem nat_bin_nat : forall n,
- bin_to_nat (nat_to_bin n) = n.
- Proof. (* exercise *) Admitted.

- Natural → binary → natural
- should preserve the input.

Induction.v · 641–650, 658–663 29 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide29.xml]

### Speaker Notes

- Convert natural numbers to binary
- Source: Induction.v, lines 641–650, 658–663
- ( ** Exercise: 3 stars, standard (nat_bin_nat) *)
- (** Write a function to convert natural numbers to binary numbers. *)
- Fixpoint nat_to_bin (n:nat) : bin
- (* REPLACE THIS LINE WITH ":= _your_definition_ ." *). Admitted.
- (** Prove that, if we start with any [nat], convert it to [bin], and
- convert it back, we get the same [nat] which we started with.
- Theorem nat_bin_nat : forall n, bin_to_nat (nat_to_bin n) = n.
- Proof.
- (* FILL IN HERE *) Admitted.
- (** [] *)

## Slide 30

Nat to Bin and Back to Nat

Let program structure guide the proof

Induct on the input natural

  - Match the proof cases to the converter recursion.

Reuse the increment theorem

  - bin_to_nat_pres_incr connects increment and conversion.

Revisit an awkward definition

  - Complicated recursion can make induction harder.

A test covers one chosen input.

The theorem establishes the round trip for every n.

Induction.v · 651–657 30 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide30.xml]

### Speaker Notes

- Let program structure guide the proof
- Source: Induction.v, lines 651–657
- Hint: This proof should go through smoothly using the previous
- exercise about [incr] as a lemma. If not, revisit your definitions
- of the functions involved and consider whether they are more
- complicated than necessary: the shape of a proof by induction will
- match the recursive structure of the program being verified, so
- make the recursions as simple as possible. *)

## Slide 31

Bin to Nat and Back to Bin (Advanced)

The reverse round trip fails

- Different bin values may denote the same number.
- Conversion need not recover the original syntax.

- Theorem bin_nat_bin_fails : forall b,
- nat_to_bin (bin_to_nat b) = b.
- Abort.

- Equivalent representations
- motivate normalization.

Induction.v · 664–677 31 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide31.xml]

### Speaker Notes

- The reverse round trip fails
- Source: Induction.v, lines 664–677
- (* ################################################################# *)
- (** * Bin to Nat and Back to Bin (Advanced) *)
- (** The opposite direction -- starting with a [bin], converting to [nat],
- then converting back to [bin] -- turns out to be problematic. That
- is, the following theorem does not hold. *)
- Theorem bin_nat_bin_fails : forall b, nat_to_bin (bin_to_nat b) = b.
- Abort.
- (** Let's explore why that theorem fails, and how to prove a modified
- version of it. We'll start with some lemmas that might seem
- unrelated, but will turn out to be relevant. *)

## Slide 32

Bin to Nat and Back to Bin (Advanced)

Prepare doubling lemmas

- Doubling links binary bits to unary arithmetic.
- First establish the unary successor property.

- Lemma double_incr : forall n : nat,
- double (S n) = S (S (double n)).
- Proof. (* exercise *) Admitted.
- Definition double_bin (b : bin) : bin
- (* supply the definition *).
- Admitted.

- Exercise: double_bin
- Keep zero canonical.

Induction.v · 678–691 32 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide32.xml]

### Speaker Notes

- Prepare doubling lemmas
- Source: Induction.v, lines 678–691
- ( ** Exercise: 2 stars, advanced (double_bin) *)
- (** Prove this lemma about [double], which we defined earlier in the
- chapter. *)
- Lemma double_incr : forall n : nat, double (S n) = S (S (double n)).
- Proof.
- (* FILL IN HERE *) Admitted.
- (** Now define a similar doubling function for [bin]. *)
- Definition double_bin (b:bin) : bin
- (* REPLACE THIS LINE WITH ":= _your_definition_ ." *). Admitted.

## Slide 33

Bin to Nat and Back to Bin (Advanced)

Check zero and increment compatibility

- A correct binary doubler must preserve Z.
- Relate doubling after incr to two increments.

- Example double_bin_zero :
- double_bin Z = Z.
- Proof. (* exercise *) Admitted.
- Lemma double_incr_bin : forall b,
- double_bin (incr b) =
- incr (incr (double_bin b)).
- Proof. (* exercise *) Admitted.

- Think about equivalent
- encodings of zero.

Induction.v · 692–705 33 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide33.xml]

### Speaker Notes

- Check zero and increment compatibility
- Source: Induction.v, lines 692–705
- (** Check that your function correctly doubles zero. *)
- Example double_bin_zero : double_bin Z = Z.
- (* FILL IN HERE *) Admitted.
- (** Prove this lemma, which corresponds to [double_incr]. *)
- Lemma double_incr_bin : forall b,
- double_bin (incr b) = incr (incr (double_bin b)).
- Proof.
- (* FILL IN HERE *) Admitted.
- (** [] *)

## Slide 34

Bin to Nat and Back to Bin (Advanced)

Choose one simplest representation

Explain the failed theorem

  - Record why equivalent encodings need not be identical.

Introduce normalize

  - Select the simplest bin for the represented number.

Traverse each bit once

  - Recurse to the end without looking ahead.

Use double_bin in normalize.

Do not implement it through bin_to_nat or nat_to_bin.

Induction.v · 706–739 34 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide34.xml]

### Speaker Notes

- Choose one simplest representation
- Source: Induction.v, lines 706–739
- (** Let's return to our desired theorem: *)
- Theorem bin_nat_bin_fails : forall b, nat_to_bin (bin_to_nat b) = b.
- Abort.
- (** The theorem fails because there are some [bin] such that we won't
- necessarily get back to the _original_ [bin], but instead to an
- "equivalent" [bin]. (We deliberately leave that notion undefined
- here for you to think about.)
- Explain in a comment, below, why this failure occurs. Your
- explanation will not be graded, but it's important that you get it
- clear in your mind before going on to the next part. If you're
- stuck on this, think about alternative implementations of
- [double_bin] that might have failed to satisfy [double_bin_zero]
- yet otherwise seem correct. *)
- (* FILL IN HERE *)
- (** To solve that problem, we can introduce a _normalization_ function
- that selects the simplest [bin] out of all the equivalent
- [bin]. Then we can prove that the conversion from [bin] to [nat] and
- back again produces that normalized, simplest [bin]. *)
- ( ** Exercise: 4 stars, advanced (bin_nat_bin) *)
- (** Define [normalize]. You will need to keep its definition as simple
- as possible for later proofs to go smoothly. Do not use
- [bin_to_nat] or [nat_to_bin], but do use [double_bin].
- Hint: Structure the recursion such that it _always_ reaches the
- end of the [bin] and _only_ processes each bit only once. Do not
- try to "look ahead" at future bits. *)

## Slide 35

Bin to Nat and Back to Bin (Advanced)

Define and check normalization

- Keep the definition simple for the main proof.
- Check intended behavior with Example proofs.

- Fixpoint normalize (b : bin) : bin
- (* use double_bin; visit each bit once *).
- Admitted.
- (* Add your own Example proofs here. *)

- Advanced exercise: bin_nat_bin
- Test before proving.

Induction.v · 740–748 35 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide35.xml]

### Speaker Notes

- Define and check normalization
- Source: Induction.v, lines 740–748
- Fixpoint normalize (b:bin) : bin
- (* REPLACE THIS LINE WITH ":= _your_definition_ ." *). Admitted.
- (** It would be wise to do some [Example] proofs to check that your definition of
- [normalize] works the way you intend before you proceed. They won't be graded,
- but fill them in below. *)
- (* FILL IN HERE *)

## Slide 36

Bin to Nat and Back to Bin (Advanced)

Prove the corrected round trip

- Recover the normalized representation.
- Let stuck proof cases reveal missing helper lemmas.

- Theorem bin_nat_bin : forall b,
- nat_to_bin (bin_to_nat b) = normalize b.
- Proof. (* advanced exercise *) Admitted.

- B0 and B1 need helpers.
- Reuse double_incr_bin.

Induction.v · 749–764 36 / 36

> [SmartArt scan unavailable: Missing required PPTX part: ppt/slides/slide36.xml]

### Speaker Notes

- Prove the corrected round trip
- Source: Induction.v, lines 749–764
- (** Finally, prove the main theorem. The inductive cases could be a
- bit tricky.
- Hint: Start by trying to prove the main statement, see where you
- get stuck, and see if you can find a lemma -- perhaps requiring
- its own inductive proof -- that will allow the main proof to make
- progress. We have one lemma for the [B0] case (which also makes
- use of [double_incr_bin]) and another for the [B1] case. *)
- Theorem bin_nat_bin : forall b, nat_to_bin (bin_to_nat b) = normalize b.
- Proof.
- (* FILL IN HERE *) Admitted.
- (** [] *)
- (* 2026-08-24 09:55 *)
