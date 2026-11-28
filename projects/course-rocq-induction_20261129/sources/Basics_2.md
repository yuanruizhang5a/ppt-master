# Basics_2

- Source: `Basics_2.pptx`
- Total slides: 64

## Slide 1

SOFTWARE FOUNDATIONS · LOGICAL FOUNDATIONS

Functional Programming in Rocq

By Yuanrui Zhang

Basics: from executable definitions to checked proofs

PROGRAM

Compute (next_working_day friday).

monday : day

Define data. Compute results. Prove properties.

Based on the supplied Basics chapter · examples and guided practice

### Speaker Notes

This lesson introduces functional programming in Rocq through the Basics chapter of Logical Foundations. We will define data, write computations over that data, and prove properties of those computations. The opening example asks for the next working day after Friday and computes Monday. Keep the distinction between a program, its result, and a claim about its behavior in mind throughout the lecture.

## Slide 2

Learning map

1 Build values

Inductive types, constructors, patterns, modules, tuples

2 Compute with functions

Recursive naturals, arithmetic, comparisons, notation

3 Prove general properties

Simplification → rewriting → case analysis

4 Put the pieces together

A grading policy, binary numbers, and homework checks

By the end

Read a definition, predict its result, and justify its behavior.Recognize when a successful test still leaves a proof to do.

### Speaker Notes

We begin with the shapes of data: constructors, patterns, modules, and tuples. Then we add recursion over natural numbers and use it for arithmetic and comparison. The proof section develops simplification, rewriting, and case analysis in that order. Finally, the grading-policy and binary examples combine the same skills in larger models. Successful learning means being able to read a definition, predict its result, and explain which proof obligation remains after testing.

## Slide 3

Why functional programming helps reasoning

Pure functions behave like mathematical functions

Understand a computation by its input → output mapping.Without side effects, no hidden state change needs explaining.

Functions are first-class values

Pass them as arguments, return them, or store them in data.

Rich data comes from a small foundation

Algebraic data types, pattern matching, and polymorphic types.

Gallina defines data and programs.

Tactics guide proofs of claims about those programs.

### Speaker Notes

A pure function can be understood as a mapping from inputs to outputs, without reasoning about hidden changes to state. This connection to mathematical functions makes both informal reasoning and formal proofs more direct. Functions are also first-class values: they can be passed, returned, and stored. Gallina provides algebraic data types, pattern matching, and polymorphic types. In this chapter, Gallina defines our programs, while tactics guide the proofs about them.

## Slide 4

Build an enumerated type

GALLINA · A NEW TYPE

Read it as a set

Inductive day : Type := | monday | tuesday | wednesday | thursday | friday | saturday | sunday.

- day is the type.
- Its seven constructorsare its seven values.
- The final period endsthe declaration.

Check monday. (* monday : day *)

Rocq's standard data types can be defined by this same mechanism.

### Speaker Notes

The Inductive declaration introduces a type called day and seven constructors belonging to it. Each constructor here takes no arguments, so the complete set of day values is explicitly enumerated. The period terminates the declaration. Checking monday reports that it has type day. Although the standard library already provides many familiar data types, rebuilding small examples makes the underlying mechanism visible.

## Slide 5

GALLINA · MATCH EACH CONSTRUCTOR

Definition next_working_day (d : day) : day := match d with | monday => tuesday | tuesday => wednesday | wednesday => thursday | thursday => friday | friday => monday | saturday => monday | sunday => monday end.

EVALUATION

next_working_day friday → mondaynext_working_day (next_working_day saturday) → tuesday

The header declares the input type and result type; the match covers every case.

### Speaker Notes

The function header says that next_working_day consumes a day and returns a day. Its match expression supplies a branch for every constructor. Friday, Saturday, and Sunday all lead to Monday; applying the function again after Saturday therefore gives Tuesday. Function application uses spaces rather than a comma-separated argument list. Ask students to predict the result for Thursday and for two successive applications starting at Friday.

## Slide 6

Three commands, three purposes

Compute asks for a value

Compute (next_working_day friday).

monday : day

Check asks for a type

Check next_working_day.

next_working_day : day → day

Example states a claim to be proved

Example friday_test :next_working_day friday = monday.

A declaration of an Example opens a proof obligation.

### Speaker Notes

Compute evaluates an expression and displays its value and type. Check reports an expression's type; checking next_working_day describes a function from days to days. Example introduces a named proposition, such as the claim that the next working day after Friday is Monday. Declaring that proposition creates a proof obligation. Computing an answer and stating a claim are related activities, but they are different commands with different purposes.

## Slide 7

A NAMED CLAIM AND ITS PROOF

- Example test_next_working_day : next_working_day (next_working_day saturday) = tuesday.
- Proof. simpl. reflexivity. Qed.

simpl: both sides reduce to tuesday.

reflexivity: the two sides are equal; no goals remain.

A third route: extract an executable program

Gallina → OCaml, Haskell, or Scheme → compiled execution.

A proof connects the Gallina program to its specification.Execution still trusts extraction and the target-language compiler.

### Speaker Notes

The example asserts that two applications of next_working_day to Saturday yield Tuesday. Simplification exposes the common computed value, and reflexivity finishes the equality. Qed closes the checked proof. The chapter also points toward extraction: a Gallina program can become OCaml, Haskell, or Scheme code for compiled execution. The proof concerns the Gallina program; confidence in execution additionally depends on extraction and the target-language compiler.

## Slide 8

Booleans are another inductive type

DATA AND COMPUTATION RULES

- Inductive bool : Type := true | false.
- Definition negb (b : bool) : bool := match b with | true => false | false => true end.

Compute (negb true). (* false : bool *)Compute (negb false). (* true : bool *)

The course rebuilds familiar types to expose their definitions.

### Speaker Notes

Booleans use exactly the same inductive mechanism as days. There are two constructors, true and false, and negb examines which one it receives. Its computation rules exchange the constructors. Evaluating negb true returns false, while negb false returns true. The point of redefining these familiar objects is to see that their behavior follows from ordinary declarations rather than an unexplained primitive operation.

## Slide 9

Conjunction and disjunction

TWO ARGUMENTS · APPLICATION IS andb true false

- Definition andb (b1 b2 : bool) : bool := match b1 with true => b2 | false => false end.
- Definition orb (b1 b2 : bool) : bool := match b1 with true => true | false => b2 end.
- Notation "x && y" := (andb x y).Notation "x || y" := (orb x y).

b1

b2

andb b1 b2

orb b1 b2

true

true

true

true

true

false

false

true

false

true

false

true

false

false

false

false

false || false || true evaluates to true.

### Speaker Notes

Conjunction and disjunction each take two boolean arguments. Conjunction returns the second input when the first is true and otherwise returns false; disjunction returns true when the first input is true and otherwise returns the second input. The four truth-table rows specify every possible input pair. The infix notations give those same functions familiar syntax without changing their meanings. For the final expression, the first disjunction is false and the remaining disjunction with true evaluates to true.

## Slide 10

CONDITIONALS INSPECT TWO-CONSTRUCTOR TYPES

- Definition negb' (b : bool) : bool := if b then false else true.
- Inductive bw : Type := bw_black | bw_white.
- Definition invert (x : bw) : bw := if x then bw_white else bw_black.
- Compute (invert bw_black).Compute (invert bw_white).

bw_white : bw

bw_black : bw

The first constructor selects then; the second selects else.The constructor names need not be true and false.

### Speaker Notes

The conditional version of negation is equivalent to the earlier match. Rocq can also use conditionals with an inductive type having exactly two constructors, so the guard need not have the particular type named bool. The first constructor selects the then branch and the second selects the else branch. In the black-and-white example, the two evaluations exchange bw_black and bw_white. Constructor order matters; the spelling of the names does not determine the branch.

## Slide 11

Read function types

CHECK AN EXPRESSION OR VERIFY ITS EXPECTED TYPE

Check true : bool.Check (negb true) : bool.Check negb : bool -> bool.Check andb : bool -> bool -> bool.

Every expression has a type—including a function

negb takes one boolean and produces a boolean.andb takes two booleans, one at a time, and produces a boolean.

Rocq can infer many omitted types.We write them explicitly to make definitions easier to read.

### Speaker Notes

Every expression has a type, including a function before it is applied. Negation has a boolean input and boolean result. Conjunction's arrow type describes two boolean inputs supplied successively, followed by a boolean result. Check can verify an explicit expected type and rejects a mismatch. Rocq often infers omitted types, but writing argument and result types helps us understand the definition. Later examples quantify over function values directly.

## Slide 12

Practice: compose boolean functions

Write the specification before the code

nandb: true when at least one input is false.andb3: true only when all three inputs are true.

WORKED IMPLEMENTATIONS · TRY YOUR OWN FIRST

- Definition nandb (b1 b2 : bool) : bool := negb (andb b1 b2).
- Definition andb3 (b1 b2 b3 : bool) : bool := andb (andb b1 b2) b3.

nandb true true → falsenandb true false → trueandb3 true true false → false

Verify every required source Example with reflexivity.

### Speaker Notes

First translate the informal behavior into a precise boolean specification. NAND is false only when both inputs are true, so composing negation with conjunction is a short implementation. The three-input conjunction is true only when all three arguments are true, which can be implemented by composing two conjunctions. These are worked exercise completions rather than definitions supplied by the chapter. Have students verify the remaining source examples with reflexivity and explain why testing all input combinations is feasible for these finite boolean functions.

## Slide 13

Constructors can carry data

BUILD A NEW TYPE FROM AN EXISTING TYPE

- Inductive rgb : Type := red | green | blue.
- Inductive color : Type := | black | white | primary (p : rgb).
- Check primary : rgb -> color.

Well typed

Ill typed

red : rgbprimary red : colorblack : color

true redred primaryprimary (primary red)

Constructors fix both the number and the types of their arguments.

### Speaker Notes

The rgb declaration is an enumeration, while color introduces a constructor that carries an rgb argument. Primary therefore has a function-like type from rgb to color, but its purpose is to build data. Primary red is a valid color. Red is not a function, true does not accept red, and primary cannot accept a color where it requires an rgb. These examples make the arity and type restrictions of constructor application concrete.

## Slide 14

PATTERNS REVEAL THE CONSTRUCTOR AND ITS CONTENTS

- Definition monochrome (c : color) : bool := match c with | black => true | white => true | primary p => false end.
- Definition isred (c : color) : bool := match c with | black => false | white => false | primary red => true | primary _ => false end.

isred (primary red) → trueisred (primary green) → false

Cases are tried in order; _ ignores a value. Here it catches the remaining rgb cases.

### Speaker Notes

Monochrome checks whether a color is black or white; the rgb payload of a primary color is irrelevant to this test. Isred needs more detail, so it first recognizes the primary red pattern. The later wildcard branch catches the primary colors not already handled. Patterns are tried in order. A variable such as p binds an argument, while the underscore avoids naming an argument that will not be used. Evaluate primary green and primary red to check that the cases express the intended distinction.

## Slide 15

Modules keep names separate

TWO DEFINITIONS CALLED foo

- Module Playground. Definition foo : rgb := blue.End Playground.
- Definition foo : bool := true.
- Check Playground.foo : rgb.Check foo : bool.

Playground.foo names the value blue.

The later unqualified foo names the value true.

We use modules to experiment without colliding with library definitions.

### Speaker Notes

The module encloses a local definition named foo. After its End declaration, Playground.foo refers to that particular rgb value. A separate unqualified foo can then be defined with type bool without losing the earlier definition. Checking each qualified or unqualified name makes the distinction explicit. The chapter uses this simple module feature to explore alternative definitions without interfering with the versions needed from the standard library.

## Slide 16

Tuples from one constructor

INSIDE Module TuplePlayground

- Inductive bit : Type := B1 | B0.
- Inductive nybble : Type := | bits (b0 b1 b2 b3 : bit).
- Definition all_zero (nb : nybble) : bool := match nb with | bits B0 B0 B0 B0 => true | bits _ _ _ _ => false end.

all_zero (bits B1 B0 B1 B0) → falseall_zero (bits B0 B0 B0 B0) → true

One constructor wraps four fields; matching unwraps them.

### Speaker Notes

A type with one constructor and several arguments can represent a tuple. The bits constructor wraps four bit values into one nybble. Pattern matching unwraps the fields: the first all_zero pattern recognizes exactly four zero bits, and the later wildcard pattern covers every remaining combination. The examples produce false for the alternating bits and true for the all-zero value. These bit constructors are scoped in TuplePlayground; later binary constructors will have the same short names but different types and arities.

## Slide 17

Natural numbers: zero and successor

INSIDE Module NatPlayground

Inductive nat : Type := | O | S (n : nat).

O represents 0S O represents 1S (S (S O)) represents 3

Two constructors generate an infinite set of finite values.O is the letter O; ordinary decimal 0 is notation.The names are arbitrary: how we use the marks gives them meaning.

### Speaker Notes

Natural numbers require an infinite collection of values, so the successor constructor carries another natural number. Zero is represented by the capital letter O, and each additional S adds one to the represented number. Every individual value is still a finite constructor expression. Ordinary decimal numerals are convenient parsing and printing notation for these values. The choice of names is arbitrary; computation over the representation is what connects these marks to their intended numerical interpretation.

## Slide 18

CONSTRUCTING DATA IS DIFFERENT FROM COMPUTING

- Definition pred (n : nat) : nat := match n with O => O | S n' => n' end.
- Definition minustwo (n : nat) : nat := match n with | O => O | S O => O | S (S n') => n' end.

pred 0 → 0 pred 3 → 2 minustwo 4 → 2Check S : nat -> nat. (* same type as pred *)

S stores a successor shape; it does not reduce by a function rule.pred and minustwo have computation rules that inspect that shape.

### Speaker Notes

Predecessor removes one successor if one is present and returns zero at the bottom. Minustwo handles zero and one explicitly, then removes two successors. These definitions have the same input and output type as S, but their roles differ: S constructs a data value, while pred and minustwo come with reduction rules that inspect data. The examples highlight both normal reductions and the zero boundary. After the chapter's experimental natural-number module ends, the unqualified nat again refers to the library version.

## Slide 19

Recursive functions: even and odd

Fixpoint ENABLES RECURSIVE CALLS

- Fixpoint even (n : nat) : bool := match n with | O => true | S O => false | S (S n') => even n' end.
- Definition odd (n : nat) : bool := negb (even n).

even 4 → even 2 → even 0 → trueodd 1 → true odd 4 → false

The recursive call uses n', a smaller piece of S (S n').

### Speaker Notes

Even needs recursion because it may repeatedly remove two successors. Zero is even, one is not, and the remaining case delegates to the strictly smaller inner value. Fixpoint permits that recursive reference, whereas the definition of odd simply reuses even and negation. Following even four through even two to even zero gives true. Odd one is true and odd four is false. Emphasize that the smaller argument is obtained by pattern matching, not by an unrestricted recursive call.

## Slide 20

ADDITION · RECURSE ON THE FIRST ARGUMENT

Fixpoint plus (n m : nat) : nat := match n with | O => m | S n' => S (plus n' m) end.

REDUCTION TRACE · Compute (plus 3 2).

plus 3 2→ S (plus 2 2)→ S (S (plus 1 2))→ S (S (S (plus 0 2)))→ S (S (S 2)) = 5

Which branch can run depends on the constructor at the front of n.

### Speaker Notes

Addition recurses on its first argument. At zero it returns the other argument; at a successor it returns a successor around a smaller addition. The trace of plus three two follows those clauses exactly until the first argument reaches zero. The result is three successors in front of two, hence five. This operational detail will matter later: a theorem with zero on the first input can compute immediately, while an unknown first input may block reduction.

## Slide 21

Multiplication reuses addition

GROUPED BINDERS: (n m : nat)

Fixpoint mult (n m : nat) : nat := match n with | O => O | S n' => plus m (mult n' m) end.

mult 3 3 → plus 3 (mult 2 3)→ plus 3 (plus 3 (plus 3 0))→ 9

Example test_mult1 : mult 3 3 = 9.Proof. simpl. reflexivity. Qed.

### Speaker Notes

Multiplication reuses addition instead of introducing another unexplained arithmetic operation. Zero copies of m give zero, and one more copy gives m plus the recursive result. The grouped binders mean that both n and m have type nat. Tracing three times three produces three additions of three and evaluates to nine. The named example records this concrete result and closes by computation. As with addition, the definition's recursion direction will influence which general equalities simplify directly.

## Slide 22

SUBTRACTION · MATCH TWO VALUES AT ONCE

Fixpoint minus (n m : nat) : nat := match n, m with | O, _ => O | S _, O => n | S n', S m' => minus n' m' end.

minus 5 2 → minus 4 1 → minus 3 0 → 3minus 2 5 → minus 1 4 → minus 0 3 → 0

Natural subtraction saturates at zero

There are no negative values in this nat type.

### Speaker Notes

The simultaneous match inspects both inputs and abbreviates nested case analysis. If the first input is zero, subtraction returns zero. If only the second input is zero, it returns the first input. If both are successors, it strips one from each and recurses. This natural-number subtraction saturates at zero: two minus five is zero, while five minus two is three. There is no negative result available in this type.

## Slide 23

Recursion practice: powers and factorial

SOURCE exp · WORKED SOLUTION factorial

- Fixpoint exp (base power : nat) : nat := match power with | O => 1 | S p => mult base (exp base p) end.
- Fixpoint factorial (n : nat) : nat := match n with | O => 1 | S n' => mult n (factorial n') end.

exp 2 3 → 8 factorial 3 → 6 factorial 5 → 120

Base case: 0! = 1. Recursive step: n! = n × (n−1)!.

### Speaker Notes

Exponentiation recurses on the exponent, with one as its zero-exponent result. Its successor branch multiplies the base by the smaller power. The factorial code is a worked completion of the source exercise: zero factorial is one, and a successor input multiplies the current number by the factorial of its predecessor. The recursive argument is the predecessor field, which is structurally smaller. The evaluated results are eight for two cubed, six for factorial three, and one hundred twenty for factorial five.

## Slide 24

Equality as a recursive computation

eqb INSPECTS BOTH NUMBERS

Fixpoint eqb (n m : nat) : bool := match n with | O => match m with | O => true | S m' => false end | S n' => match m with | O => false | S m' => eqb n' m' end end.

eqb 2 2 → eqb 1 1 → eqb 0 0 → trueeqb 2 3 → eqb 1 2 → eqb 0 1 → false

Notation "x =? y" := (eqb x y) (at level 70) : nat_scope.

### Speaker Notes

Even equality testing can be programmed through pattern matching. Two zeros are equal; zero and successor are unequal; and two successors are compared by recursively comparing their inner numbers. The nested matches shown here could also be written as a simultaneous match. The traces for two and two, and for two and three, eventually expose either the matching-zero or mismatched-constructor case. The equals-question-mark notation refers to this boolean-valued function.

## Slide 25

LESS-THAN-OR-EQUAL · THEN STRICT LESS-THAN

- Fixpoint leb (n m : nat) : bool := match n with | O => true | S n' => match m with | O => false | S m' => leb n' m' end end.
- Definition ltb (n m : nat) : bool := leb (S n) m.

2 <=? 2 → true 2 <=? 4 → true 4 <=? 2 → false2 <? 2 → false 2 <? 4 → true 4 <? 2 → false

- The notations <=? and <? stand for leb and ltb.
- ltb is a worked exercise solution: reuse leb rather than invent recursion.

### Speaker Notes

Less-than-or-equal returns true immediately when its first argument is zero. A positive first argument exceeds zero; if both inputs are successors, comparison continues with their predecessors. Strict less-than can then be defined without another Fixpoint: n is strictly below m exactly when the successor of n is at most m. The examples include equality and both comparison directions. The less-than-or-equal-question-mark and less-than-question-mark notations are executable boolean tests.

## Slide 26

Boolean equality versus a proposition

An executable question

A claim to establish

- Check (2 =? 3).(* bool *)
- Compute (2 =? 3).(* false : bool *)

- Check (2 = 3).
- (* Prop *)
- Example two_eq_two :2 = 2.

Different types, different jobs

=? computes true or false; = forms a logical proposition.A boolean test can itself appear inside a proposition:

(2 =? 3) = false

### Speaker Notes

An equality test and an equality proposition have different types and different jobs. Two equals-question-mark three is an expression of type bool and evaluates to false. Two equals three is a proposition, of type Prop, for which one might attempt to provide evidence. An Example declaration similarly states a proposition. A boolean expression can also occur inside a proposition: the claim that the computed test equals false is itself something we can prove. Avoid treating the test and its correctness claim as interchangeable.

## Slide 27

Notation changes syntax, not definitions

PARSER AND PRETTY-PRINTER INSTRUCTIONS

- Notation "x + y" := (plus x y) (at level 50, left associativity) : nat_scope.
- Notation "x * y" := (mult x y) (at level 40, left associativity) : nat_scope.
- 1 + 2 * 3 * 4 parses as 1 + ((2 * 3) * 4)

Precedence, associativity, scope

Lower precedence levels bind more tightly (levels range 0–100).Associativity chooses grouping: left, right, or no associativity.Scopes distinguish overloaded symbols: (x * y)%nat.0%nat and 0%Z refer to different numeric types.

### Speaker Notes

Notation instructs the parser and pretty-printer; it does not change the underlying functions. Lower numerical precedence levels bind more tightly, so multiplication at level forty binds more tightly than addition at level fifty. Left associativity groups the multiplications from left to right. The displayed parenthesized expression makes both choices visible. Scopes resolve overloaded symbols and numerals: the nat annotation selects natural-number notation, while the Z annotation selects integer notation. These optional details are useful when a printed expression looks ambiguous.

## Slide 28

Why structural recursion matters

ACCEPTED: THE RECURSIVE ARGUMENT IS A SUBTERM

Fixpoint plus' (n m : nat) : nat := match n with | O => m | S n' => S (plus' n' m) end.

Rocq checks that some argument decreases structurally.Here n' is obtained by taking apart S n'.This ensures recursive evaluation eventually reaches a base case.

Termination is not enough for this checker

A terminating algorithm may still be rejected if its decreaseis not recognizable as structural. Optional exercise: find one.

### Speaker Notes

The recursive call in plus-prime uses n-prime, a strict structural subterm exposed by matching a successor. Rocq recognizes the decrease and knows that evaluation must eventually reach the zero case. Its Fixpoint checking requires a recognizable structural decrease in some argument. This is a conservative check, not a solver for every possible termination argument. A program that does terminate can therefore still be rejected in this form. The chapter's optional exercise asks students to find such an example without leaving rejected code active in a submission.

## Slide 29

From examples to general theorems

ONE INSTANCE VERSUS EVERY NATURAL NUMBER

- Example plus_1_1 : 1 + 1 = 2.Proof. simpl. reflexivity. Qed.
- Theorem plus_O_n : forall n : nat, 0 + n = n.Proof. intros n. simpl. reflexivity. Qed.

The same kernel checks both claims

forall n means the proof must work for an arbitrary n.HTML prints ∀; source files use the keyword forall.Example, Theorem, and Lemma differ mainly in writing style.Tactics are commands between Proof and Qed.

### Speaker Notes

The first example proves a particular arithmetic equality. The second statement quantifies over every natural number, but its proof can still be very short because zero plus an arbitrary number reduces by definition. The keyword forall in the source is rendered as the universal-quantifier symbol in the HTML. Example, Theorem, and Lemma are primarily stylistic choices of declaration name. The tactics between Proof and Qed guide construction of the evidence that Rocq checks.

## Slide 30

READ THE GOAL AND THE CONTEXT

Theorem plus_O_n : forall n : nat, 0 + n = n.Proof. intros n. simpl. reflexivity. Qed.

The proof state changes one tactic at a time

Start: goal forall n : nat, 0 + n = nintros n: n : nat | goal 0 + n = nsimpl: n : nat | goal n = nreflexivity: no goals remain

The context records what is currently available.The goal records what remains to establish.intros can choose a different name: the reasoning is unchanged.

### Speaker Notes

Read a proof state as available information together with an outstanding obligation. Initially the goal is universally quantified. Intros names an arbitrary natural number and moves it into the context, leaving the body of the claim as the goal. Simplification changes zero plus n into n. Reflexivity closes the resulting n equals n goal. The name chosen by intros need not match the binder spelling, although consistent naming generally makes the proof easier to follow.

## Slide 31

What simplification can establish

0 + n reduces even when n is unknown

plus matches its first argument, which is already O.

plus O n → n

n + 0 is blocked when n is unknown

The match cannot choose O or S n' yet.Mathematical truth alone does not make a term reduce.

A SHORTER CHECKED PROOF

Proof. intros n. reflexivity. Qed.

reflexivity computes and unfolds when checking equality.simpl is useful for displaying an understandable intermediate goal.

### Speaker Notes

The first input to addition determines its next computation step. A zero first input chooses the zero branch even if the other number is unknown. An unknown first input prevents the match from selecting a branch, so n plus zero does not simplify in the same way. This is a distinction about reduction, not a claim that right-zero addition is false. Reflexivity itself performs computation and unfolding to check equality, so the separate simpl tactic can be omitted from this easy proof. We often retain simpl to observe an understandable intermediate state.

## Slide 32

REWRITE USING AN EQUALITY HYPOTHESIS

- Theorem plus_id_example : forall n m : nat, n = m -> n + n = m + m.
- Proof. intros n m H. rewrite -> H. reflexivity.Qed.

H : n = m goal: n + n = m + mrewrite -> H. m + m = m + mrewrite <- H. would instead yield n + n = n + n.

In a theorem, -> means implication; in rewrite, it gives direction.rewrite H defaults to left-to-right replacement.

### Speaker Notes

Intros brings the two numbers and the equality assumption into the context. Since the numbers are arbitrary, computation alone does not connect their sums. Rewriting with H replaces n by m throughout the goal, leaving identical sums on both sides. Reversing the rewrite would replace m by n and also finish this example. The arrow in the theorem denotes implication; the arrow supplied to rewrite specifies replacement direction. Without an explicit rewrite arrow, the default is left to right.

## Slide 33

Rewrite using a quantified theorem

LIBRARY STATEMENTS · NOTICE THEIR ORIENTATION

mult_n_O : forall n, 0 = n * 0mult_n_Sm : forall n m, n * m + n = n * S m

ROCQ INFERS THE QUANTIFIED ARGUMENT AT EACH USE

- Theorem mult_n_0_m_0 : forall p q : nat, p * 0 + q * 0 = 0.
- Proof. intros p q. rewrite <- mult_n_O. rewrite <- mult_n_O. reflexivity.Qed.

Goal sequence: p * 0 + q * 0 = 0 → 0 + q * 0 = 0 → 0 + 0 = 0.

### Speaker Notes

Rewrite can use an established theorem as well as a local equality assumption. The orientation of the library multiplication theorem is zero equals n times zero, so a backward rewrite replaces a multiplication by zero with zero. Rocq matches the quantified variable to the needed input. Two such rewrites turn the sum of the two zero products into zero plus zero. The successor-multiplication theorem will be useful in the next exercise. Always inspect the statement's direction rather than guessing it from its name.

## Slide 34

WORKED EXERCISE · CHAIN TWO EQUALITIES

- Theorem plus_id_exercise : forall n m o : nat, n = m -> m = o -> n + m = m + o.
- Proof. intros n m o Hnm Hmo. rewrite -> Hnm. rewrite -> Hmo. reflexivity. Qed.

WORKED EXERCISE · MULTIPLICATION BY ONE

- Theorem mult_n_1 : forall p : nat, p * 1 = p.
- Proof. intros p. rewrite <- mult_n_Sm. rewrite <- mult_n_O. reflexivity. Qed.

p * 1 = p → p * 0 + p = p → 0 + p = p

### Speaker Notes

In the chained-equality exercise, the first hypothesis replaces n by m, and the second replaces m by o. The goal then has the same sum on both sides. In the multiplication-by-one exercise, view one as successor zero and use the successor theorem backward. This gives p times zero plus p; the zero-product theorem then turns it into zero plus p. Reflexivity finishes because addition computes on its first argument. Both examples use the statements and tactics already introduced in the chapter.

## Slide 35

Qed, Admitted, and Abort

Qed. — finish a checked proof

Every remaining goal must already be solved.The named theorem is now available to later proofs.

Admitted. — accept an unproved statement

Useful as a temporary development placeholder.Later proofs may depend on it, so acceptance is not full assurance.Track assumptions and return to discharge them.

Abort. — abandon the current declaration

The attempted theorem is not added to the environment.

Homework: preserve unfinished exercises with Admitted, not Abort.

### Speaker Notes

Qed records a theorem only after all proof obligations have been solved. Admitted records the statement without evidence, which is useful temporarily but leaves an assumption that can propagate to later theorems. Abort abandons the declaration entirely, so the attempted theorem is unavailable afterward. These distinctions matter for both development and grading. An unfinished homework exercise should retain its required name and declaration with Admitted, rather than disappear through Abort. Admitted helper lemmas must not be mistaken for completed assurance.

## Slide 36

FAILED ATTEMPT · SIMPLIFICATION IS BLOCKED

- Theorem plus_1_neq_0_firsttry : forall n : nat, (n + 1) =? 0 = false.
- Proof. intros n. simpl. (* no progress *)Abort.

UNCHANGED GOAL

n : nat | (n + 1) =? 0 = false

Find the unknown match argument

plus first inspects n, but n has no known constructor.eqb then inspects n + 1, which is also stuck. Split on n.

### Speaker Notes

This attempt deliberately shows a failure, not an accepted proof. After intros, simpl makes no progress on the test that n plus one is unequal to zero. Addition first needs to inspect n, and equality testing then needs the result of that blocked addition. The goal is still mathematically true, but its relevant constructor is not visible. The useful next question is whether n is zero or a successor. Abort lets the source leave the failed attempt behind before giving the successful proof.

## Slide 37

Destruct exposes the constructors

ONE GOAL BECOMES TWO

- Theorem plus_1_neq_0 : forall n : nat, (n + 1) =? 0 = false.
- Proof. intros n. destruct n as [| n'] eqn:E.
- - reflexivity.
- - reflexivity.Qed.

- Case O: (0 + 1) =? 0 → false
- Case S n': (S n' + 1) =? 0 → falseS (n' + 1) cannot match O.

[| n'] names no field for O and one field for S.eqn:E retains the case equation; bullets separate the obligations.

### Speaker Notes

Destruct replaces one obligation with a separate obligation for each constructor of nat. The intro pattern contains no argument name for zero and one argument name for successor. Keeping eqn E records the corresponding case equation for orientation. In the zero case, the calculation reduces one compared with zero to false. In the successor case, the sum visibly starts with a successor, which already suffices to distinguish it from zero. Neither branch needs to know the exact value of the predecessor. Both close by reflexivity.

## Slide 38

CASE ANALYSIS OVER BOOLEANS

- Theorem negb_involutive : forall b : bool, negb (negb b) = b.
- Proof. intros b. destruct b eqn:E.
- - reflexivity.
- - reflexivity.Qed.

Case b = true

negb (negb true) → negb false → true

Case b = false

negb (negb false) → negb true → false

Two cases cover the whole type, so negation is its own inverse.

### Speaker Notes

To show that negation is its own inverse, split the unknown boolean into its two constructors. For true, the inner negation produces false and the outer negation produces true. For false, the corresponding reduction returns false. Each constructor case therefore matches its original input. Because these are all possible boolean values, the case split establishes the universal property. No constructor fields need names in this example.

## Slide 39

NESTED CASES · COMMUTATIVITY OF andb

- Theorem andb_commutative : forall b c, andb b c = andb c b.
- Proof. intros b c. destruct b eqn:Eb.
- - destruct c eqn:Ec. + reflexivity. (* true, true *) + reflexivity. (* true, false *)
- - destruct c eqn:Ec. + reflexivity. (* false, true *) + reflexivity. (* false, false *)Qed.

Each branch checks one row of the full two-input truth table.The outer - bullets handle b; the inner + bullets handle c.Finish one goal before moving to the next bullet.

### Speaker Notes

Conjunction commutativity involves two unknown booleans. Splitting the first boolean and then the second within each branch produces four obligations, corresponding exactly to the full truth table. Each side then computes to the same result. The minus bullets identify the outer cases, and the plus bullets identify the inner cases. Bullets communicate the structure and also help ensure one obligation is finished before the next begins. This is an exhaustive proof for this finite input type, rather than a sample of cases.

## Slide 40

Keep subgoals readable

BRACES CAN DELIMIT NESTED SUBPROOFS

- intros b c. destruct b.{ destruct c. { reflexivity. } { reflexivity. } }{ destruct c. { reflexivity. } { reflexivity. } }
- (* -, +, * and repeated bullets also separate levels. *)

Introduce and destruct in one step

intros [| n]. (* two nat constructors *)intros [] []. (* four cases for two booleans *)

Intro patterns are concise but do not retain an eqn:E equation.Explicit names and bullets make larger proofs easier to maintain.

### Speaker Notes

Curly braces provide another way to mark the beginning and end of each subproof. Nested bullet symbols and repeated bullets can also distinguish levels. Intro patterns combine introduction and immediate case analysis: the natural-number pattern creates zero and successor cases, while two empty patterns create the four combinations for two booleans. The shorthand omits the retained equation supplied by eqn E in an explicit destruct. Choose names and formatting that keep the proof readable rather than compressing it as far as possible.

## Slide 41

WORKED EXERCISE · SIMPLIFY A HYPOTHESIS

- Theorem andb_true_elim2 : forall b c : bool, andb b c = true -> c = true.
- Proof. intros b c H. destruct b.
- - simpl in H. rewrite -> H. reflexivity.
- - simpl in H. destruct c. + reflexivity. + rewrite -> H. reflexivity.Qed.

- If b = true, simpl in H gives exactly c = true.
- If b = false, H becomes false = true.
- In the c = false branch, rewriting H turns the goal into true = true.
- A contradictory assumption can be used with the tactics already learned.

### Speaker Notes

This worked proof demonstrates that simplification can target a hypothesis as well as the goal. When b is true, simplification of H gives c equals true, which can directly rewrite the goal. When b is false, H simplifies to the contradictory equation false equals true. Splitting c makes one goal reflexive; in the other, rewriting with that contradictory equation also makes both sides identical. The proof deliberately uses only the tactics learned so far. Simplifying before another destruct keeps the reasoning focused.

## Slide 42

Functions are values in theorem statements

WORKED EXERCISE · IDENTITY APPLIED TWICE

- Theorem identity_fn_applied_twice : forall (f : bool -> bool), (forall x, f x = x) -> forall b, f (f b) = b.
- Proof. intros f H b. rewrite H. rewrite H. reflexivity. Qed.

WORKED EXERCISE · NEGATION APPLIED TWICE

- Theorem negation_fn_applied_twice : forall (f : bool -> bool), (forall x, f x = negb x) -> forall b, f (f b) = b.
- Proof. intros f H b. rewrite H. rewrite H. rewrite negb_involutive. reflexivity. Qed.

The hypothesis describes an arbitrary function; rewrite applies it at needed inputs.

### Speaker Notes

The quantified object f is itself a function value. In the identity exercise, H describes its behavior on every boolean argument, allowing rewrite to remove both applications in f of f of b. In the negation exercise, the corresponding hypothesis replaces each function application with negation. The result then follows from the previously established involution theorem. These are worked completions of the two higher-order exercises. The proofs reason from the behavior required of f without inspecting its implementation.

## Slide 43

Choose a proof tactic deliberately

Quantifier or premise in the goal? → intros

Known constructors permit computation? → simpl

Sides equal after computation? → reflexivity

An equality connects the expressions? → rewrite

An unknown constructor blocks progress? → destruct

PRACTICE · SELECT THE FIRST USEFUL STEP

forall n, 0 =? (n + 1) = falseforall b c, andb b c = orb b c -> b = c

The second exercise is optional: simplify useful cases before splitting again.

- destruct provides cases, but no induction hypothesis.
- A recursive datatype does not automatically make every proof a case-only proof.

### Speaker Notes

Select tactics by the current obstruction. Intros handles quantifiers and assumptions, simpl exposes computation, reflexivity checks equality after reduction, rewrite uses an available equality, and destruct reveals an unknown constructor. The reversed equality-test exercise invites a natural-number split. The optional conjunction-versus-disjunction exercise benefits from simplifying a hypothesis after a carefully chosen boolean split. Destruct does not provide an induction hypothesis; properties that depend recursively on an arbitrary smaller value will require stronger methods later.

## Slide 44

Model a course grading policy

INSIDE Module LateDays

- Inductive letter : Type := A | B | C | D | F.
- Inductive modifier : Type := Plus | Natural | Minus.
- Inductive grade : Type := | Grade (l : letter) (m : modifier).
- Inductive comparison : Type := Eq | Lt | Gt.

Grade A Minus represents A−Grade C Natural represents C

- We can compute decisions and prove policy properties in one model.
- This is the chapter's example policy, not a statement of this course's actual rules.

### Speaker Notes

The grading example builds a model from letters and modifiers. Grade wraps the two fields into one value, so A minus and plain C are represented by specific constructor applications. The comparison type reports less than, equal, or greater than, rather than only a boolean answer. The resulting model supports both computation and theorems about policy behavior. Treat this as the textbook's example policy; the slide does not assert that it is the instructor's actual grading rule.

## Slide 45

COMPARE LETTERS · A > B > C > D > F

Definition letter_comparison (l1 l2 : letter) : comparison := match l1, l2 with | A, A => Eq | A, _ => Gt | B, A => Lt | B, B => Eq | B, _ => Gt | C, (A | B) => Lt | C, C => Eq | C, _ => Gt | D, (A | B | C) => Lt | D, D => Eq | D, _ => Gt | F, (A | B | C | D) => Lt | F, F => Eq end.

B versus A → Lt; D versus D → Eq; B versus F → Gt.

modifier_comparison uses the same pattern, ordered Plus > Natural > Minus.

### Speaker Notes

Letter comparison orders A above B, B above C, C above D, and D above F. The cases are tried in order, so a wildcard branch covers only the remaining possibilities. Alternative patterns abbreviate multiple cases, such as C compared with either A or B. The concrete evaluations give less than for B against A, equal for D against D, and greater than for B against F. Modifier comparison uses the same technique with Plus above Natural above Minus. A useful helper theorem states that any letter compared with itself produces Eq; its proof is a case split.

## Slide 46

Compare grades lexicographically

WORKED SOLUTION · COMPARE LETTERS FIRST

Definition grade_comparison (g1 g2 : grade) : comparison := match g1, g2 with | Grade l1 m1, Grade l2 m2 => match letter_comparison l1 l2 with | Eq => modifier_comparison m1 m2 | Lt => Lt | Gt => Gt end end.

A− versus B+ → Gt A− versus A+ → Lt

F+ versus F+ → Eq B− versus C+ → Gt

Only letter ties need modifiers. Avoid enumerating all grade pairs.

### Speaker Notes

Unpack both grades, then inspect the result of comparing their letters. A less-than or greater-than letter result already decides the grade comparison. Only Eq requires looking at the modifiers. Consequently A minus exceeds B plus, whereas A minus is below A plus. Identical F plus grades compare equal, and B minus exceeds C plus. This lexicographic organization avoids enumerating every pair of grades and also gives later proofs a manageable case structure.

## Slide 47

LOWER A LETTER · SATURATE AT F

Definition lower_letter (l : letter) : letter := match l with | A => B | B => C | C => D | D => F | F => F end.

The tempting theorem is false

forall l, letter_comparison (lower_letter l) l = Lt

COUNTEREXAMPLE l = F

lower_letter F = Fletter_comparison F F = Eq (* not Lt *)

A stuck proof can reveal a missing precondition, not a missing tactic.

### Speaker Notes

The lowering function moves each letter down one level but leaves F fixed because the type contains no lower letter. The unqualified assertion that lowering always produces a strictly smaller letter therefore fails. At input F, both arguments of letter comparison are F, so the result is Eq rather than Lt. The problem is the statement's missing precondition, not an unusually difficult F branch. A failed proof attempt is useful evidence when it exposes a concrete counterexample.

## Slide 48

Repair the statement with a precondition

WORKED PROOF · EXCLUDE THE BOTTOM LETTER

- Theorem lower_letter_lowers : forall l : letter, letter_comparison F l = Lt -> letter_comparison (lower_letter l) l = Lt.
- Proof. intros l H. destruct l.
- - reflexivity. (* A *)
- - reflexivity. (* B *)
- - reflexivity. (* C *)
- - reflexivity. (* D *)
- - simpl in H. simpl. rewrite H. reflexivity.Qed.

The hypothesis says F is strictly below l.For l = F it becomes Eq = Lt, an impossible assumption.For the four other letters, the conclusion computes directly.

### Speaker Notes

The corrected claim assumes that F is strictly below the input letter. The A, B, C, and D cases then compute directly. In the F case, the hypothesis simplifies to Eq equals Lt, which is incompatible with the comparison results. The displayed rewrite-based proof can use that equation to finish the impossible branch with the tactics already available. This illustrates a general specification lesson: state a strict decrease only above the saturation boundary.

## Slide 49

WORKED SOLUTION · LOWER A GRADE ONE STEP

Definition lower_grade (g : grade) : grade := match g with | Grade l Plus => Grade l Natural | Grade l Natural => Grade l Minus | Grade l Minus => match l with | F => Grade F Minus | _ => Grade (lower_letter l) Plus end end.

A+ → A → A− → B+ → B → B− → C+ → …

At the bottom: F+ → F → F− → F−.

Handle the modifier first; inspect the letter only for rollover.

### Speaker Notes

Lowering a grade changes the modifier before changing the letter. Plus becomes Natural, Natural becomes Minus, and Minus rolls over to Plus on the next lower letter. The special F-minus case remains F-minus instead of wrapping upward to F-plus. The visible chain illustrates the ordinary steps, while the bottom chain shows saturation explicitly. Handling the modifier first produces a short nested match and avoids enumerating all fifteen possible grade values. This is a worked solution to the source exercise.

## Slide 50

TEST RESULTS · READ “LOWER” AT THE BOUNDARIES

lower_grade (Grade A Plus) → Grade A Naturallower_grade (Grade A Natural) → Grade A Minuslower_grade (Grade A Minus) → Grade B Pluslower_grade (Grade F Natural) → Grade F Minuslower_grade (Grade F Minus) → Grade F Minus

PROPERTY TO PROVE · STRICT DECREASE ABOVE F−

forall g : grade, grade_comparison (Grade F Minus) g = Lt -> grade_comparison (lower_grade g) g = Lt

- Proof plan: unpack Grade, split the modifier, then rewrite.Only Minus needs letter cases; use lower_grade_F_Minus at F−.
- Two lowerings of B− give C; three give C−.

### Speaker Notes

The examples check the main transitions, including letter rollover and the fixed bottom value. Two applications to B minus produce C Natural, while three produce C Minus. The general theorem requires the initial grade to be strictly above F minus. For its proof, unpack the grade and split the modifier; Plus and Natural use the helper that a letter compared with itself is Eq. Only Minus requires letter cases, and the bottom case uses lower_grade_F_Minus together with the precondition. The complete checked proof is retained in the accompanying verification file.

## Slide 51

Express the late-day policy exactly

Late days

Penalty

Starting from A+

0–8

No lowering

A+

9–16

One step

A

17–20

Two steps

A−

21 or more

Three steps

B+

A step changes the modifier before crossing a letter boundary.Three steps usually cross one letter; the bottom remains F−.Test both sides of every threshold: 8/9, 16/17, and 20/21.

### Speaker Notes

The example policy has four exact intervals: zero through eight days, nine through sixteen, seventeen through twenty, and twenty-one or more. They apply zero, one, two, and three lowering steps respectively. Starting from A plus, the resulting grades are A plus, A Natural, A Minus, and B plus. A step is a modifier step, not necessarily a whole letter. Saturation at F minus remains in effect. Test both sides of each threshold to catch off-by-one errors.

## Slide 52

IMPLEMENT THE THRESHOLDS WITH BOOLEAN GUARDS

Definition apply_late_policy (late_days : nat) (g : grade) : grade := if late_days <? 9 then g else if late_days <? 17 then lower_grade g else if late_days <? 21 then lower_grade (lower_grade g) else lower_grade (lower_grade (lower_grade g)).

CHECKED RESULTS · g = Grade A Plus

days 8 → A+ days 9 → A days 16 → Adays 17 → A− days 20 → A− days 21 → B+

Each false guard rules out earlier bands; evaluation picks exactly one branch.

### Speaker Notes

The nested conditionals translate the interval table into executable code. If the first guard is true, no lowering occurs. Otherwise the later guards choose one, two, or three applications of lower_grade. Starting from A plus, days eight and nine distinguish no penalty from one step; sixteen and seventeen distinguish one step from two; twenty and twenty-one distinguish two steps from three. These checked computations validate the boundary examples. They will also help us interpret the hypotheses of the policy theorems.

## Slide 53

Expose a definition with an equality lemma

apply_late_policy_unfold states that the function applicationequals its defining conditional expression. Its proof is reflexivity.

WORKED EXERCISE · NO PENALTY WITH FEWER THAN 9 DAYS

- Theorem no_penalty_for_mostly_on_time : forall (late_days : nat) (g : grade), (late_days <? 9 = true) -> apply_late_policy late_days g = g.
- Proof. intros late_days g H. rewrite apply_late_policy_unfold. rewrite H. reflexivity.Qed.

if late_days <? 9 then g else ... = g→ if true then g else ... = g → g = g

### Speaker Notes

The unfold lemma states that apply_late_policy equals its defining conditional expression and can be proved by reflexivity. Rewriting with that equality exposes the guard while staying within the chapter's elementary tactic toolkit. In the no-penalty theorem, H says that the first guard evaluates to true. Rewriting H therefore selects the unchanged-grade branch. The remaining goal is g equals g and closes by reflexivity. The proof covers every grade and every late-day count satisfying that boolean hypothesis.

## Slide 54

WORKED EXERCISE · SELECT THE 9–16 DAY BAND

- Theorem grade_lowered_once : forall (late_days : nat) (g : grade), (late_days <? 9 = false) -> (late_days <? 17 = true) -> apply_late_policy late_days g = lower_grade g.
- Proof. intros late_days g H9 H17. rewrite apply_late_policy_unfold. rewrite H9. rewrite H17. reflexivity.Qed.

H9 selects the outer else branch.H17 selects the next then branch.The remaining goal is lower_grade g = lower_grade g.

Practice: formulate the boolean hypotheses for the two-step and three-step bands.

### Speaker Notes

The one-step theorem has two guard hypotheses. H9 says that the first threshold test is false, which moves evaluation into the outer else branch. H17 says the next threshold test is true, selecting exactly one call to lower_grade. After exposing the definition and rewriting those two hypotheses, the goal is reflexive. The original exercise heading uses a slightly different spelling, but the theorem's declared name is grade_lowered_once. Ask students to formulate the guard assumptions needed for the two-step and three-step intervals.

## Slide 55

Binary numbers use a recursive datatype

THREE CONSTRUCTORS · A DIFFERENT REPRESENTATION

Inductive bin : Type := | Z | B0 (n : bin) | B1 (n : bin).

Z represents zero.

B0 n represents twice the value of n.

B1 n represents twice the value of n, plus one.

- Unary values chain S constructors; binary values chain bits.
- These B0/B1 take an argument; the earlier tuple bits had no arguments.

### Speaker Notes

Binary numerals reuse the idea of an inductive representation but have three constructors. Z denotes zero. B0 wraps an inner numeral with a low zero bit, doubling its value, while B1 doubles the inner value and adds one. Unlike the earlier tuple bit constructors, these constructors each carry a recursive argument. The representation is more compact than unary numerals for larger values. Its orientation is chosen to make operations such as increment easy to express through pattern matching.

## Slide 56

Read the least-significant bit first

The outermost constructor is the low-order bit.

Decimal

Constructor expression

Usual binary

0

Z

0

1

B1 Z

1

2

B0 (B1 Z)

10

3

B1 (B1 Z)

11

4

B0 (B0 (B1 Z))

100

8

B0 (B0 (B0 (B1 Z)))

1000

Comprehension check: what does B0 Z represent?Zero again. Different constructor values can denote the same number.

### Speaker Notes

Read the outermost, leftmost constructor as the least-significant bit, which is opposite to the usual written order of binary digits. For example, B0 of B1 of Z denotes two, whose usual binary spelling is one-zero. Another outer B0 doubles the value to four, and another doubles it to eight. B1 of B1 of Z denotes three. B0 Z denotes zero, so the representation permits distinct constructor expressions for the same natural-number value. Keep represented numerical equality separate from literal constructor equality.

## Slide 57

WORKED SOLUTION · INCREMENT WITH CARRY

Fixpoint incr (m : bin) : bin := match m with | Z => B1 Z | B0 n => B1 n | B1 n => B0 (incr n) end.

3 → 4 · PROPAGATE CARRY THROUGH TWO B1 CONSTRUCTORS

incr (B1 (B1 Z))→ B0 (incr (B1 Z))→ B0 (B0 (incr Z))→ B0 (B0 (B1 Z))

- A low bit 0 becomes 1; a low bit 1 becomes 0 and carries.
- Another check: incr (B1 Z) = B0 (B1 Z), representing 1 → 2.

### Speaker Notes

Increment handles the low-order bit first. Z becomes one, a B0 becomes B1 without changing the remaining numeral, and a B1 becomes B0 while carrying into a recursive increment of the inner numeral. The trace from three to four carries through two B1 constructors before reaching Z. The final B0 of B0 of B1 of Z has usual binary spelling one-zero-zero. The smaller example from one to two uses the same carry rule once. Each recursive call uses a constructor field, so it is structurally decreasing.

## Slide 58

WORKED SOLUTION · INTERPRET THE CONSTRUCTOR SEQUENCE

Fixpoint bin_to_nat (m : bin) : nat := match m with | Z => 0 | B0 n => 2 * bin_to_nat n | B1 n => 1 + 2 * bin_to_nat n end.

bin_to_nat (B0 (B1 Z))→ 2 * (1 + 2 * 0)→ 2

MORE EVALUATIONS

bin_to_nat (B0 (B0 (B0 (B1 Z)))) = 8

### Speaker Notes

Conversion gives the representation an explicit natural-number interpretation. Z maps to zero, B0 doubles the recursively converted inner value, and B1 adds one to that doubled value. The displayed calculation for B0 of B1 of Z gives two times one, hence two. The larger example with three outer zero bits gives eight. This is a worked exercise completion, and its definition follows directly from the intended meanings of the three constructors. Compare it with the unary representation rather than treating the notation as ordinary left-to-right binary digits.

## Slide 59

Tests check instances; proofs generalize

CONCRETE TESTS CAN BE PROVED BY COMPUTATION

- Example test_bin_incr3 : incr (B1 (B1 Z)) = B0 (B0 (B1 Z)).
- Proof. reflexivity. Qed.
- Example test_bin_incr5 : bin_to_nat (incr (B1 Z)) = 1 + bin_to_nat (B1 Z).
- Proof. reflexivity. Qed.

The general correctness question remains

forall b, bin_to_nat (incr b) = 1 + bin_to_nat b

This property quantifies over every binary constructor sequence.The source returns to its proof later; the tests do not establish it.

### Speaker Notes

The concrete increment and conversion examples can be proved by reflexivity because all their inputs are fully known constructor expressions. They check both the resulting representation and its interpreted natural-number value. The general property below instead quantifies over every binary numeral: interpreting increment should add one to the interpreted value. The passing examples do not establish that universal claim. The chapter deliberately leaves general reasoning about such recursively defined behavior for the next stage of the course.

## Slide 60

Integrated practice: exercise map

Definitions and computation

nandb · andb3 · factorial · ltb · binary (incr and bin_to_nat)

Rewrite and case-analysis practice

plus_id_exercise · mult_n_1 · andb_true_elim2zero_nbeq_plus_1 · identity_fn_applied_twicenegation_fn_applied_twice

Model, compare, and establish guarantees

letter_comparison_Eq · grade_comparison · lower_letter_lowerslower_grade · lower_grade_lowers · both late-policy theorems

Optional challenges: decreasing and andb_eq_orb.

For each task: state the behavior, test boundaries, then inspect the proof obligations.

### Speaker Notes

Use this page to locate practice by the skill it develops. The definition exercises test whether students can turn a specification into boolean or recursive code. The equality and boolean exercises practice selecting a small sequence of rewrites and case splits, including reasoning about function values. The grading exercises connect data modeling, comparison, a saturating transformation, and policy theorems. Decreasing and andb_eq_orb are optional challenges. For every task, state the intended behavior, inspect boundary examples, and then identify the remaining general proof obligation.

## Slide 61

Compile and run the chapter checks

TERMINAL · SAVE Basics.v FIRST · RUN IN THE LF DIRECTORY

- rocq compile -Q . LF Basics.v
- rocq compile -Q . LF BasicsTest.v
- # Alternative with the supplied build setup:make BasicsTest.vo

The _CoqProject file should contain -Q . LF.

Basics.v exports String for the course tooling:

From Stdlib Require Export String.

Check missing exercises, statement types, and assumptions.Running it is optional; it is a useful check before submission.

### Speaker Notes

Save the source file before compiling. Run the Basics compilation first and then the test-file compilation, using the LF logical-library mapping shown here. With the supplied build setup and the matching _CoqProject entry, make BasicsTest.vo is an alternative. The String export in Basics supports the course tooling. The test output reports missing exercises, statement types, and assumptions. Running this script is an optional convenience, but it can reveal submission problems before the instructor's grading process does.

## Slide 62

Read assumptions and submit safely

Two separate questions

Type OK? You proved the required statement without changing it.Closed under the global context? No unproved assumptions remain.A listed axiom can expose an Admitted theorem or helper dependency.

Check the course's allowed-axiom list separately.The final exercise summary does not replace the type check above it.Manually graded exercises still need human review.

Submission checklist

Keep exercise names and statements; do not delete skipped tasks.Use Admitted for unfinished work, including dependent main proofs.Submit the assignment files, not BasicsTest.v or Preface.v.

### Speaker Notes

A type check and an assumption audit answer separate questions. The first checks that the theorem still states the required claim; the second exposes unproved dependencies. Closed under the global context means there are no such unproved assumptions in that check. Compare any listed axioms with the course's allowed list and inspect type results even if the final exercise summary looks successful. Keep names and statements intact, retain unfinished tasks with Admitted, and also admit a main proof that relies on an admitted helper as the source instructions require. Submit the assignment files rather than the supplied test and preface files; manually graded exercises still need human assessment.

## Slide 63

One connected mental model

Constructors → values

Inductive declarations say exactly how data is built.

Patterns + structural recursion → computation

Definitions consume those shapes and calculate results.

Propositions + tactics → checked proofs

Compute, replace equals, or split on constructors.

The same ideas explain grades and binary numbers,and establish program properties.

### Speaker Notes

The lesson can now be read as one connected chain. Inductive declarations determine how values are built, and pattern matching exposes those shapes. Structural recursion turns the exposed structure into terminating computations. Propositions describe the desired properties, while tactics organize checked evidence through computation, rewriting, and cases. The grading policy and binary numerals use these same ingredients with different representations. This mental model is more useful than memorizing isolated command names.

## Slide 64

Check your understanding

1 Explain why primary red is valid but primary (primary red) is not.

2 Why does 0 + n reduce while n + 0 can get stuck?

3 When do you need rewrite, and when do you need destruct?

4 Which boundary cases challenge “lowering always decreases”?

5 What is still missing after seven passing binary tests?

PREDICT, THEN CHECK

Compute (bin_to_nat (incr (B1 (B1 Z)))).Check primary.

Results: 4 : nat and primary : rgb → color.

Next: use stronger proof methods when the property follows recursive structure.

### Speaker Notes

Primary expects an rgb, so primary red is valid but nesting primary supplies a color where rgb is required. Zero plus n reduces because addition matches its first argument; n plus zero can be blocked by that unknown constructor. Rewriting needs a useful equality, while destruct exposes constructor cases. Strict lowering must account for F and F minus, and passing binary tests still leave universal correctness to prove. The final computations give four as the interpreted value after incrementing three, and rgb to color as the type of primary. The next step is to develop proof methods that follow recursive structure more deeply.
