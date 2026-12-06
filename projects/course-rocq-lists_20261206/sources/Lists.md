[![Software Foundations Logo](common/media/image/sf_logo_sm.png)](https://softwarefoundations.cis.upenn.edu)

[Volume 1: Logical Foundations](index.html)

- [Table of Contents](toc.html)
- [Index](coqindex.html)
- [Roadmap](deps.html)

# ListsWorking with Structured Data

From LF Require Export [Induction](Induction.html#).  
Module [NatList](#NatList).

# Pairs of Numbers

In an Inductive type definition, each constructor can take
any number of arguments -- none (as with true and O), one (as
with S), or more than one (as with nybble and the following):

Inductive [natprod](#NatList.natprod) : Type :=  
  | [pair](#NatList.pair) ([n1](#n<sub>1</sub>:3) [n2](#n<sub>2</sub>:4) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)).

This declaration can be read: "The one and only way to
construct a pair of numbers is by applying the constructor pair
to two arguments of type nat."

Check ([pair](Lists.html#NatList.pair) 3 5) : [natprod](Lists.html#NatList.natprod).

Functions for extracting the first and second components of a pair
can then be defined by pattern matching.

Definition [fst](#NatList.fst) ([p](#p:5) : [natprod](Lists.html#NatList.natprod)) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat) :=  
  match [p](Lists.html#p:5) with  
  | [pair](Lists.html#NatList.pair) x y ⇒ x  
  end.  

---

Definition [snd](#NatList.snd) ([p](#p:7) : [natprod](Lists.html#NatList.natprod)) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat) :=  
  match [p](Lists.html#p:7) with  
  | [pair](Lists.html#NatList.pair) x y ⇒ y  
  end.  

---

Compute ([fst](Lists.html#NatList.fst) ([pair](Lists.html#NatList.pair) 3 5)).  
(\* ===> 3 \*)

Since pairs will be used heavily in what follows, it will be
convenient to write them with the standard mathematical notation
(x,y) instead of pair x y. We can tell Rocq to allow this with
a Notation declaration.

Notation ["](#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)( x , y )" := ([pair](Lists.html#NatList.pair) x y).

The new notation can be used both in expressions and in pattern
matches.

Compute ([fst](Lists.html#NatList.fst) [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)3[,](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)5[)](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)).  

---

Definition [fst'](#NatList.fst') ([p](#p:9) : [natprod](Lists.html#NatList.natprod)) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat) :=  
  match [p](Lists.html#p:9) with  
  | [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)x[,](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)y[)](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>) ⇒ x  
  end.  

---

Definition [snd'](#NatList.snd') ([p](#p:11) : [natprod](Lists.html#NatList.natprod)) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat) :=  
  match [p](Lists.html#p:11) with  
  | [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)x[,](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)y[)](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>) ⇒ y  
  end.  

---

Definition [swap\_pair](#NatList.swap_pair) ([p](#p:13) : [natprod](Lists.html#NatList.natprod)) : [natprod](Lists.html#NatList.natprod) :=  
  match [p](Lists.html#p:13) with  
  | [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)x[,](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)y[)](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>) ⇒ [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)y[,](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)x[)](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)  
  end.

Note that pattern-matching on a pair (with parentheses: (x, y))
is not to be confused with the "multiple pattern" syntax (with no
parentheses: x, y) that we have seen previously. The above
examples illustrate pattern matching on a pair with elements x
and y, whereas, for example, the definition of minus in
[Basics](Basics.html) performs pattern matching on the values n and m:
  
       Fixpoint minus (n m : nat) : nat :=  
         match n, m with  
         | O , \_ ⇒ O  
         | S \_ , O ⇒ n  
         | S n', S m' ⇒ minus n' m'  
         end.
 The distinction is minor, but it is worth understanding that they
are not the same. For instance, the following definitions are
ill-formed:
  
        (\* Can't match on a pair with multiple patterns: \*)  
        Definition bad\_fst (p : natprod) : nat :=  
          match p with  
          | x, y ⇒ x  
          end.  
  
        (\* Can't match on multiple values with pair patterns: \*)  
        Definition bad\_minus (n m : nat) : nat :=  
          match n, m with  
          | (O , \_ ) ⇒ O  
          | (S \_ , O ) ⇒ n  
          | (S n', S m') ⇒ bad\_minus n' m'  
          end.
If we state properties of pairs in a slightly peculiar way, we can
sometimes complete their proofs with just reflexivity and its
built-in simplification:

Theorem [surjective\_pairing'](#NatList.surjective_pairing') : ∀ ([n](#n:15) [m](#m:16) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)),  
  [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)[n](Lists.html#n:15)[,](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)[m](Lists.html#m:16)[)](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)[fst](Lists.html#NatList.fst) [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)[n](Lists.html#n:15)[,](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)[m](Lists.html#m:16)[),](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>) [snd](Lists.html#NatList.snd) [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)[n](Lists.html#n:15)[,](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)[m](Lists.html#m:16)[))](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>).  
Proof.  
  reflexivity. Qed.

But just reflexivity is not enough if we state the lemma in a more
natural way:

Theorem [surjective\_pairing\_stuck](#NatList.surjective_pairing_stuck) : ∀ ([p](#p:17) : [natprod](Lists.html#NatList.natprod)),  
  [p](Lists.html#p:17) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)[fst](Lists.html#NatList.fst) [p](Lists.html#p:17)[,](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>) [snd](Lists.html#NatList.snd) [p](Lists.html#p:17)[)](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>).  
Proof.  
  simpl. (\* Doesn't reduce anything! \*)  
Abort.

Instead, we need to expose the structure of p so that
simpl can perform the pattern match in fst and snd. We can
do this with destruct.

Theorem [surjective\_pairing](#NatList.surjective_pairing) : ∀ ([p](#p:18) : [natprod](Lists.html#NatList.natprod)),  
  [p](Lists.html#p:18) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)[fst](Lists.html#NatList.fst) [p](Lists.html#p:18)[,](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>) [snd](Lists.html#NatList.snd) [p](Lists.html#p:18)[)](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>).  
Proof.  
  intros p. destruct p as [n m]. simpl. reflexivity. Qed.

Notice that, by contrast with the behavior of destruct on
nats, where it generates two subgoals, destruct generates just
one subgoal here. That's because natprods can only be
constructed in one way.

#### Exercise: 1 star, standard (snd\_fst\_is\_swap)

Theorem [snd\_fst\_is\_swap](#NatList.snd_fst_is_swap) : ∀ ([p](#p:19) : [natprod](Lists.html#NatList.natprod)),  
  [(](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>)[snd](Lists.html#NatList.snd) [p](Lists.html#p:19)[,](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>) [fst](Lists.html#NatList.fst) [p](Lists.html#p:19)[)](Lists.html#3797a507925d1a8b76f7e11d37069da<sub>7</sub>) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [swap\_pair](Lists.html#NatList.swap_pair) [p](Lists.html#p:19).  
Proof.  
  (\* FILL IN HERE \*) Admitted.  
☐

#### Exercise: 1 star, standard, optional (fst\_swap\_is\_snd)

Theorem [fst\_swap\_is\_snd](#NatList.fst_swap_is_snd) : ∀ ([p](#p:20) : [natprod](Lists.html#NatList.natprod)),  
  [fst](Lists.html#NatList.fst) ([swap\_pair](Lists.html#NatList.swap_pair) [p](Lists.html#p:20)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [snd](Lists.html#NatList.snd) [p](Lists.html#p:20).  
Proof.  
  (\* FILL IN HERE \*) Admitted.  
☐

# Lists of Numbers

Generalizing the definition of pairs, we can describe the
type of *lists* of numbers like this: "A list is either the empty
list or else a pair of a number and another list."

Inductive [natlist](#NatList.natlist) : Type :=  
  | [nil](#NatList.nil)  
  | [cons](#NatList.cons) ([n](#n:23) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) ([l](#l:24) : [natlist](Lists.html#natlist:21)).

For example, here is a three-element list:

Definition [mylist](#NatList.mylist) := [cons](Lists.html#NatList.cons) 1 ([cons](Lists.html#NatList.cons) 2 ([cons](Lists.html#NatList.cons) 3 [nil](Lists.html#NatList.nil))).

As with pairs, it is convenient to write lists in familiar
notation. The following declarations allow us to use :: as an
infix cons operator and square brackets as an "outfix" notation
for constructing lists.

Notation ["](#NatList.:::x_'::'_x)x :: l" := ([cons](Lists.html#NatList.cons) x l)  
                     (at level 60, right associativity).  
Notation ["](#f5cee4f22b9033d1d704f9d537452cd<sub>0</sub>)[ ]" := [nil](Lists.html#NatList.nil).  
Notation ["](#62815778618d6f51cd0f9ac90bf0e8be)[ x ; .. ; y ]" := ([cons](Lists.html#NatList.cons) x .. ([cons](Lists.html#NatList.cons) y [nil](Lists.html#NatList.nil)) ..).

It is not necessary to understand the details of these
declarations, but here is roughly what's going on in case you are
interested. The "right associativity" annotation tells Rocq how to
parenthesize expressions involving multiple uses of :: so that,
for example, the next three declarations mean exactly the same
thing:

Definition [mylist1](#NatList.mylist1) := 1 [::](Lists.html#NatList.:::x_'::'_x) [(](Lists.html#NatList.:::x_'::'_x)2 [::](Lists.html#NatList.:::x_'::'_x) [(](Lists.html#NatList.:::x_'::'_x)3 [::](Lists.html#NatList.:::x_'::'_x) [nil](Lists.html#NatList.nil)[))](Lists.html#NatList.:::x_'::'_x).  
Definition [mylist2](#NatList.mylist2) := 1 [::](Lists.html#NatList.:::x_'::'_x) 2 [::](Lists.html#NatList.:::x_'::'_x) 3 [::](Lists.html#NatList.:::x_'::'_x) [nil](Lists.html#NatList.nil).  
Definition [mylist3](#NatList.mylist3) := [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).

The "at level 60" part tells Rocq how to parenthesize
expressions that involve both :: and some other infix operator.
For example, since we defined + as infix notation for the plus
function at level 50,
  
  Notation "x + y" := (plus x y) (at level 50, left associativity).
 the + operator will bind tighter than ::, so 1 + 2 :: [3]
will be parsed, as we'd expect, as (1 + 2) :: [3] rather than 1
+ (2 :: [3]).(Expressions like "1 + 2 :: [3]" can be a little confusing when
you read them in a .v file. The inner brackets, around 3,
indicate a list, but the outer brackets, which are invisible in
the HTML rendering, are there to instruct the "rocq doc" tool that
the bracketed part should be displayed as Rocq code rather than
running text.)The second and third Notation declarations above introduce the
standard square-bracket notation for lists; the right-hand side of
the third one illustrates Rocq's syntax for declaring n-ary
notations and translating them to nested sequences of binary
constructors.Again, don't worry if some of these parsing details are puzzling:
all the notations you'll need in this course will be defined for
you.

### Repeat

Next let's look at several functions for constructing and
manipulating lists. First is the repeat function, which takes a
number n and a count and returns a list of length count in
which every element is n.

Fixpoint [repeat](#NatList.repeat) ([n](#n:25) [count](#count:26) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) : [natlist](Lists.html#NatList.natlist) :=  
  match [count](Lists.html#count:26) with  
  | [O](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#O) ⇒ [nil](Lists.html#NatList.nil)  
  | [S](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#S) count' ⇒ [n](Lists.html#n:25) [::](Lists.html#NatList.:::x_'::'_x) [(](Lists.html#NatList.:::x_'::'_x)[repeat](Lists.html#repeat:27) [n](Lists.html#n:25) count'[)](Lists.html#NatList.:::x_'::'_x)  
  end.

### Length

The length function calculates the length of a list.

Fixpoint [length](#NatList.length) ([l](#l:29):[natlist](Lists.html#NatList.natlist)) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat) :=  
  match [l](Lists.html#l:29) with  
  | [nil](Lists.html#NatList.nil) ⇒ [O](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#O)  
  | h [::](Lists.html#NatList.:::x_'::'_x) t ⇒ [S](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#S) ([length](Lists.html#length:30) t)  
  end.

### Append

The app function appends (concatenates) two lists.

Fixpoint [app](#NatList.app) ([l1](#l<sub>1</sub>:32) [l2](#l<sub>2</sub>:33) : [natlist](Lists.html#NatList.natlist)) : [natlist](Lists.html#NatList.natlist) :=  
  match [l1](Lists.html#l<sub>1</sub>:32) with  
  | [nil](Lists.html#NatList.nil) ⇒ [l2](Lists.html#l<sub>2</sub>:33)  
  | h [::](Lists.html#NatList.:::x_'::'_x) t ⇒ h [::](Lists.html#NatList.:::x_'::'_x) [(](Lists.html#NatList.:::x_'::'_x)[app](Lists.html#app:34) t [l2](Lists.html#l<sub>2</sub>:33)[)](Lists.html#NatList.:::x_'::'_x)  
  end.

Since app will be used extensively, it is again convenient
to have an infix operator for it.

Notation ["](#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>)x ++ y" := ([app](Lists.html#NatList.app) x y)  
                     (right associativity, at level 60).  

---

Example [test\_app1](#NatList.test_app1): [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).  
Proof. reflexivity. Qed.  
Example [test\_app2](#NatList.test_app2): [nil](Lists.html#NatList.nil) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).  
Proof. reflexivity. Qed.  
Example [test\_app3](#NatList.test_app3): [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [nil](Lists.html#NatList.nil) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).  
Proof. reflexivity. Qed.

### Head and Tail

Here are two more handy functions for working with lists.
The hd function returns the first element (the "head") of the
list, while tl returns everything but the first element (the
"tail"). Since the empty list has no first element, we pass
a default value to be returned in that case.

Definition [hd](#NatList.hd) ([default](#default:36) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) ([l](#l:37) : [natlist](Lists.html#NatList.natlist)) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat) :=  
  match [l](Lists.html#l:37) with  
  | [nil](Lists.html#NatList.nil) ⇒ [default](Lists.html#default:36)  
  | h [::](Lists.html#NatList.:::x_'::'_x) t ⇒ h  
  end.  

---

Definition [tl](#NatList.tl) ([l](#l:39) : [natlist](Lists.html#NatList.natlist)) : [natlist](Lists.html#NatList.natlist) :=  
  match [l](Lists.html#l:39) with  
  | [nil](Lists.html#NatList.nil) ⇒ [nil](Lists.html#NatList.nil)  
  | h [::](Lists.html#NatList.:::x_'::'_x) t ⇒ t  
  end.  

---

Example [test\_hd1](#NatList.test_hd<sub>1</sub>): [hd](Lists.html#NatList.hd) 0 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 1.  
Proof. reflexivity. Qed.  
Example [test\_hd2](#NatList.test_hd<sub>2</sub>): [hd](Lists.html#NatList.hd) 0 [[]](Lists.html#f5cee4f22b9033d1d704f9d537452cd<sub>0</sub>) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 0.  
Proof. reflexivity. Qed.  
Example [test\_tl](#NatList.test_tl): [tl](Lists.html#NatList.tl) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).  
Proof. reflexivity. Qed.

### Exercises

#### Exercise: 2 stars, standard, especially useful (list\_funs)

Complete the definitions of nonzeros, oddmembers, and
countoddmembers below. Have a look at the tests to understand
what these functions should do.

Fixpoint [nonzeros](#NatList.nonzeros) ([l](#l:41):[natlist](Lists.html#NatList.natlist)) : [natlist](Lists.html#NatList.natlist)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_nonzeros](#NatList.test_nonzeros):  
  [nonzeros](Lists.html#NatList.nonzeros) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)0[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)0[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)0[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)0[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).  
  (\* FILL IN HERE \*) Admitted.  

---

Fixpoint [oddmembers](#NatList.oddmembers) ([l](#l:43):[natlist](Lists.html#NatList.natlist)) : [natlist](Lists.html#NatList.natlist)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_oddmembers](#NatList.test_oddmembers):  
  [oddmembers](Lists.html#NatList.oddmembers) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)0[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)0[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)0[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)0[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).  
  (\* FILL IN HERE \*) Admitted.

For the next problem, countoddmembers, we're giving you a header
that uses the keyword Definition instead of Fixpoint. The
point of stating the question this way is to encourage you to
implement the function by using already-defined functions, rather
than writing your own recursive definition.

Definition [countoddmembers](#NatList.countoddmembers) ([l](#l:45):[natlist](Lists.html#NatList.natlist)) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_countoddmembers1](#NatList.test_countoddmembers1):  
  [countoddmembers](Lists.html#NatList.countoddmembers) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)0[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 4.  
  (\* FILL IN HERE \*) Admitted.  

---

Example [test\_countoddmembers2](#NatList.test_countoddmembers2):  
  [countoddmembers](Lists.html#NatList.countoddmembers) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)0[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 0.  
  (\* FILL IN HERE \*) Admitted.  

---

Example [test\_countoddmembers3](#NatList.test_countoddmembers3):  
  [countoddmembers](Lists.html#NatList.countoddmembers) [nil](Lists.html#NatList.nil) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 0.  
  (\* FILL IN HERE \*) Admitted.  
☐

#### Exercise: 3 stars, advanced (alternate)

Complete the following definition of alternate, which
interleaves two lists into one, alternating between elements taken
from the first list and elements from the second. See the tests
below for more specific examples.Hint: there are natural ways of writing alternate that fail to
satisfy Rocq's requirement that all Fixpoint definitions be
*structurally recursive*, as mentioned in [Basics](Basics.html). If you
encounter this difficulty, consider pattern matching against both
lists at the same time with the "multiple pattern" syntax we've
seen before.

Fixpoint [alternate](#NatList.alternate) ([l1](#l<sub>1</sub>:46) [l2](#l<sub>2</sub>:47) : [natlist](Lists.html#NatList.natlist)) : [natlist](Lists.html#NatList.natlist)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_alternate1](#NatList.test_alternate1):  
  [alternate](Lists.html#NatList.alternate) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)6[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)6[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).  
  (\* FILL IN HERE \*) Admitted.  

---

Example [test\_alternate2](#NatList.test_alternate2):  
  [alternate](Lists.html#NatList.alternate) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)6[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)6[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).  
  (\* FILL IN HERE \*) Admitted.  

---

Example [test\_alternate3](#NatList.test_alternate3):  
  [alternate](Lists.html#NatList.alternate) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).  
  (\* FILL IN HERE \*) Admitted.  

---

Example [test\_alternate4](#NatList.test_alternate4):  
  [alternate](Lists.html#NatList.alternate) [[]](Lists.html#f5cee4f22b9033d1d704f9d537452cd<sub>0</sub>) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)20[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)30[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)20[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)30[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).  
  (\* FILL IN HERE \*) Admitted.  
☐

### Bags via Lists

A bag (or multiset) is like a set, except that each element
can appear multiple times rather than just once. One way of
representating a bag of numbers is as a list.

Definition [bag](#NatList.bag) := [natlist](Lists.html#NatList.natlist).

#### Exercise: 3 stars, standard, especially useful (bag\_functions)

Complete the following definitions for the functions count,
sum, add, and member for bags.

Fixpoint [count](#NatList.count) ([v](#v:49) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) ([s](#s:50) : [bag](Lists.html#NatList.bag)) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.

All these proofs can be completed with reflexivity.

Example [test\_count1](#NatList.test_count1): [count](Lists.html#NatList.count) 1 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 3.  
 (\* FILL IN HERE \*) Admitted.  
Example [test\_count2](#NatList.test_count2): [count](Lists.html#NatList.count) 6 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 0.  
 (\* FILL IN HERE \*) Admitted.

Multiset sum is similar to set union: sum a b contains all
the elements of a and those of b. (Mathematicians usually
define union on multisets a little bit differently -- using max
instead of sum -- which is why we don't call this operation
union.)We've deliberately given you a header that does not give explicit
names to the arguments. Implement sum in terms of an
already-defined function, without changing the header.

Definition [sum](#NatList.sum) : [bag](Lists.html#NatList.bag) [→](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#::type_scope:x_'->'_x) [bag](Lists.html#NatList.bag) [→](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#::type_scope:x_'->'_x) [bag](Lists.html#NatList.bag)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_sum1](#NatList.test_sum1): [count](Lists.html#NatList.count) 1 ([sum](Lists.html#NatList.sum) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 3.  
 (\* FILL IN HERE \*) Admitted.  

---

Definition [add](#NatList.add) ([v](#v:52) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) ([s](#s:53) : [bag](Lists.html#NatList.bag)) : [bag](Lists.html#NatList.bag)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_add1](#NatList.test_add1): [count](Lists.html#NatList.count) 1 ([add](Lists.html#NatList.add) 1 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 3.  
 (\* FILL IN HERE \*) Admitted.  
Example [test\_add2](#NatList.test_add2): [count](Lists.html#NatList.count) 5 ([add](Lists.html#NatList.add) 1 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 0.  
 (\* FILL IN HERE \*) Admitted.  

---

Fixpoint [member](#NatList.member) ([v](#v:54) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) ([s](#s:55) : [bag](Lists.html#NatList.bag)) : [bool](Basics.html#bool)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_member1](#NatList.test_member1): [member](Lists.html#NatList.member) 1 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [true](Basics.html#true).  
 (\* FILL IN HERE \*) Admitted.  

---

Example [test\_member2](#NatList.test_member2): [member](Lists.html#NatList.member) 2 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [false](Basics.html#false).  
(\* FILL IN HERE \*) Admitted.  
☐

#### Exercise: 3 stars, standard, optional (bag\_more\_functions)

Here are some more bag functions for you to practice with.When remove\_one is applied to a bag without the number to
remove, it should return the same bag unchanged. (This exercise
is optional, but students following the advanced track will need
to fill in the definition of remove\_one for a later
exercise.)

Fixpoint [remove\_one](#NatList.remove_one) ([v](#v:57) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) ([s](#s:58) : [bag](Lists.html#NatList.bag)) : [bag](Lists.html#NatList.bag)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_remove\_one1](#NatList.test_remove_one1):  
  [count](Lists.html#NatList.count) 5 ([remove\_one](Lists.html#NatList.remove_one) 5 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 0.  
  (\* FILL IN HERE \*) Admitted.  

---

Example [test\_remove\_one2](#NatList.test_remove_one2):  
  [count](Lists.html#NatList.count) 5 ([remove\_one](Lists.html#NatList.remove_one) 5 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 0.  
  (\* FILL IN HERE \*) Admitted.  

---

Example [test\_remove\_one3](#NatList.test_remove_one3):  
  [count](Lists.html#NatList.count) 4 ([remove\_one](Lists.html#NatList.remove_one) 5 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 2.  
  (\* FILL IN HERE \*) Admitted.  

---

Example [test\_remove\_one4](#NatList.test_remove_one4):  
  [count](Lists.html#NatList.count) 5 ([remove\_one](Lists.html#NatList.remove_one) 5 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 1.  
  (\* FILL IN HERE \*) Admitted.  

---

Fixpoint [remove\_all](#NatList.remove_all) ([v](#v:60):[nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) ([s](#s:61):[bag](Lists.html#NatList.bag)) : [bag](Lists.html#NatList.bag)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_remove\_all1](#NatList.test_remove_all1): [count](Lists.html#NatList.count) 5 ([remove\_all](Lists.html#NatList.remove_all) 5 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 0.  
 (\* FILL IN HERE \*) Admitted.  
Example [test\_remove\_all2](#NatList.test_remove_all2): [count](Lists.html#NatList.count) 5 ([remove\_all](Lists.html#NatList.remove_all) 5 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 0.  
 (\* FILL IN HERE \*) Admitted.  
Example [test\_remove\_all3](#NatList.test_remove_all3): [count](Lists.html#NatList.count) 4 ([remove\_all](Lists.html#NatList.remove_all) 5 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 2.  
 (\* FILL IN HERE \*) Admitted.  
Example [test\_remove\_all4](#NatList.test_remove_all4): [count](Lists.html#NatList.count) 5 ([remove\_all](Lists.html#NatList.remove_all) 5 [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) 0.  
 (\* FILL IN HERE \*) Admitted.  

---

Fixpoint [included](#NatList.included) ([s1](#s<sub>1</sub>:63) : [bag](Lists.html#NatList.bag)) ([s2](#s<sub>2</sub>:64) : [bag](Lists.html#NatList.bag)) : [bool](Basics.html#bool)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_included1](#NatList.test_included1): [included](Lists.html#NatList.included) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [true](Basics.html#true).  
 (\* FILL IN HERE \*) Admitted.  
Example [test\_included2](#NatList.test_included2): [included](Lists.html#NatList.included) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [false](Basics.html#false).  
 (\* FILL IN HERE \*) Admitted.  
☐

#### Exercise: 2 stars, standard, optional (add\_inc\_count)

Adding a value to a bag should increase the value's count by one.
State this as a theorem and prove it in Rocq.

(\*  
Theorem add\_inc\_count : ...  
Proof.  
  ...  
Qed.  
\*)  

---

(\* Do not modify the following line: \*)  
Definition [manual\_grade\_for\_add\_inc\_count](#NatList.manual_grade_for_add_inc_count) : [option](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#option) ([nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)[×](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#11c698c8685bb8ab1cf725545c085ac<sub>4</sub>)[string](https://rocq-prover.org/doc/V9.0.0/stdlib//Stdlib.Strings.String.html#string)) := [None](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#None).  
☐

# Reasoning About Lists

As with numbers, simple facts about list-processing
functions can sometimes be proved entirely by simplification. For
example, just reflexivity is enough for this theorem...

Theorem [nil\_app](#NatList.nil_app) : ∀ [l](#l:66) : [natlist](Lists.html#NatList.natlist),  
  [[]](Lists.html#f5cee4f22b9033d1d704f9d537452cd<sub>0</sub>) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [l](Lists.html#l:66) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [l](Lists.html#l:66).  
Proof. reflexivity. Qed.

...because the [] is substituted into the "scrutinee" (the
expression whose value is being "scrutinized" by the match) in the
definition of app, allowing the match itself to be simplified.Also, as with numbers, it is sometimes helpful to perform case
analysis on the possible shapes -- empty or non-empty -- of an unknown
list.

Theorem [tl\_length\_pred](#NatList.tl_length_pred) : ∀ [l](#l:67):[natlist](Lists.html#NatList.natlist),  
  [pred](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Peano.html#pred) ([length](Lists.html#NatList.length) [l](Lists.html#l:67)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [length](Lists.html#NatList.length) ([tl](Lists.html#NatList.tl) [l](Lists.html#l:67)).  
Proof.  
  intros l. destruct l as [| n l'].  
  - (\* l = nil \*)  
    reflexivity.  
  - (\* l = cons n l' \*)  
    reflexivity. Qed.

Here, the nil case works because we've chosen to define
tl nil = nil. Notice that the as annotation on the destruct
tactic here introduces two names, n and l', corresponding to
the fact that the cons constructor for lists takes two
arguments (the head and tail of the list it is constructing).Usually, though, interesting theorems about lists require
induction for their proofs. We'll see how to do this next.(Micro-Sermon: As we get deeper into this material, simply
*reading* proof scripts will not help you very much. Rather, it
is important to step through the details of each one using Rocq and
think about what each step achieves. Otherwise it is more or less
guaranteed that the exercises will make no sense when you get to
them. 'Nuff said.)

## Induction on Lists

Proofs by induction over datatypes like natlist are a
little less familiar than standard natural number induction, but
the idea is equally simple. Each Inductive declaration defines
a set of data values that can be built up using the declared
constructors. For example, a boolean can be either true or
false; a number can be either O or else S applied to another
number; and a list can be either nil or else cons applied to a
number and a list. Moreover, applications of the declared
constructors to one another are the *only* possible shapes that
elements of an inductively defined set can have.This last fact directly gives rise to a way of reasoning about
inductively defined sets: a number is either O or else it is S
applied to some *smaller* number; a list is either nil or else
it is cons applied to some number and some *smaller* list;
etc. Thus, if we have in mind some proposition P that mentions a
list l and we want to argue that P holds for *all* lists, we
can reason as follows:

- First, show that P is true of l when l is nil.
- Then show that P is true of l when l is cons n l' for
  some number n and some smaller list l', assuming that P
  is true for l'.

Since larger lists can always be broken down into smaller ones,
eventually reaching nil, these two arguments together establish
the truth of P for all lists l.Here's a concrete example:

Theorem [app\_assoc](#NatList.app_assoc) : ∀ [l1](#l<sub>1</sub>:68) [l2](#l<sub>2</sub>:69) [l3](#l<sub>3</sub>:70) : [natlist](Lists.html#NatList.natlist),  
  [(](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>)[l1](Lists.html#l<sub>1</sub>:68) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [l2](Lists.html#l<sub>2</sub>:69)[)](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [l3](Lists.html#l<sub>3</sub>:70) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [l1](Lists.html#l<sub>1</sub>:68) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [(](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>)[l2](Lists.html#l<sub>2</sub>:69) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [l3](Lists.html#l<sub>3</sub>:70)[)](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>).  
Proof.  
  intros l1 l2 l3. induction l1 as [| n l1' IHl1'].  
  - (\* l1 = nil \*)  
    reflexivity.  
  - (\* l1 = cons n l1' \*)  
    simpl. rewrite → IHl1'. reflexivity. Qed.

Notice that, as we saw with induction on natural numbers,
the as... clause provided to the induction tactic gives a name
to the induction hypothesis corresponding to the smaller list
l1' in the cons case.Once again, this Rocq proof is not especially illuminating as a
static document -- it is easy to see what's going on if you are
reading the proof in an interactive Rocq session and you can see
the current goal and context at each point, but this state is not
visible in the written-down parts of the Rocq proof. So a
natural-language proof -- one written for human readers -- would
include more explicit signposts; in particular, it helps the
reader stay oriented to remind them exactly what the induction
hypothesis is in the second case.For comparison, here is an informal proof of the same theorem.*Theorem*: For all lists l1, l2, and l3,
(l1 ++ l2) ++ l3 = l1 ++ (l2 ++ l3).*Proof*: By induction on l1.

- First, suppose l1 = []. We must show
    
         ([] ++ l2) ++ l3 = [] ++ (l2 ++ l3),
   which follows directly from the definition of ++.
- Next, suppose l1 = n::l1', with
    
         (l1' ++ l2) ++ l3 = l1' ++ (l2 ++ l3)
   (the induction hypothesis). We must show
    
         ((n :: l1') ++ l2) ++ l3 = (n :: l1') ++ (l2 ++ l3).
   By the definition of ++, this follows from
    
         n :: ((l1' ++ l2) ++ l3) = n :: (l1' ++ (l2 ++ l3)),
   which is immediate from the induction hypothesis. ☐

### Generalizing Statements

In some situations, it is necessary to generalize a
statement in order to prove it by induction. Intuitively, the
reason is that a more general statement also yields a more general
(stronger) inductive hypothesis. If you find yourself stuck in a
proof, it may help to step back and see whether you can prove a
stronger statement.

Theorem [repeat\_double\_firsttry](#NatList.repeat_double_firsttry) : ∀ [c](#c:71) [n](#n:72): [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat),  
  [repeat](Lists.html#NatList.repeat) [n](Lists.html#n:72) [c](Lists.html#c:71) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [repeat](Lists.html#NatList.repeat) [n](Lists.html#n:72) [c](Lists.html#c:71) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [repeat](Lists.html#NatList.repeat) [n](Lists.html#n:72) ([c](Lists.html#c:71) [+](Basics.html#0dacc1786c5ba797d47dd85006231633) [c](Lists.html#c:71)).  
Proof.  
  intros c. induction c as [| c' IHc'].  
  - (\* c = 0 \*)  
    intros n. simpl. reflexivity.  
  - (\* c = S c' \*)  
    intros n. simpl.  
    (\*  Now we seem to be stuck.  The IH cannot be used to  
        rewrite repeat n (c' + S c'): it only works  
        for repeat n (c' + c'). If the IH were more liberal here  
        (e.g., if it worked for an arbitrary second summand),  
        the proof would go through. \*)  
Abort.

To get a more general inductive hypothesis, we can generalize
the statement as follows:

Theorem [repeat\_plus](#NatList.repeat_plus): ∀ [c1](#c<sub>1</sub>:73) [c2](#c<sub>2</sub>:74) [n](#n:75): [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat),  
    [repeat](Lists.html#NatList.repeat) [n](Lists.html#n:75) [c1](Lists.html#c<sub>1</sub>:73) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [repeat](Lists.html#NatList.repeat) [n](Lists.html#n:75) [c2](Lists.html#c<sub>2</sub>:74) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [repeat](Lists.html#NatList.repeat) [n](Lists.html#n:75) ([c1](Lists.html#c<sub>1</sub>:73) [+](Basics.html#0dacc1786c5ba797d47dd85006231633) [c2](Lists.html#c<sub>2</sub>:74)).  
Proof.  
  intros c1 c2 n.  
  induction c1 as [| c1' IHc1'].  
  - simpl. reflexivity.  
  - simpl.  
    rewrite <- IHc1'.  
    reflexivity.  
  Qed.

### Reversing a List

For a slightly more involved example of inductive proof over
lists, suppose we use app to define a list-reversing function
rev:

Fixpoint [rev](#NatList.rev) ([l](#l:76):[natlist](Lists.html#NatList.natlist)) : [natlist](Lists.html#NatList.natlist) :=  
  match [l](Lists.html#l:76) with  
  | [nil](Lists.html#NatList.nil) ⇒ [nil](Lists.html#NatList.nil)  
  | h [::](Lists.html#NatList.:::x_'::'_x) t ⇒ [rev](Lists.html#rev:77) t [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)h[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)  
  end.  

---

Example [test\_rev1](#NatList.test_rev1): [rev](Lists.html#NatList.rev) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be).  
Proof. reflexivity. Qed.  
Example [test\_rev2](#NatList.test_rev2): [rev](Lists.html#NatList.rev) [nil](Lists.html#NatList.nil) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [nil](Lists.html#NatList.nil).  
Proof. reflexivity. Qed.

For something a bit more challenging, let's prove that
reversing a list does not change its length. Our first attempt
gets stuck in the successor case...

Theorem [rev\_length\_firsttry](#NatList.rev_length_firsttry) : ∀ [l](#l:79) : [natlist](Lists.html#NatList.natlist),  
  [length](Lists.html#NatList.length) ([rev](Lists.html#NatList.rev) [l](Lists.html#l:79)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [length](Lists.html#NatList.length) [l](Lists.html#l:79).  
Proof.  
  intros l. induction l as [| n l' IHl'].  
  - (\* l = nil \*)  
    reflexivity.  
  - (\* l = n :: l' \*)  
    (\* This is the tricky case.  Let's begin as usual  
       by simplifying. \*)  
    simpl.  
    (\* Now we seem to be stuck: the goal is an equality  
       involving ++, but we don't have any useful equations  
       in either the immediate context or in the global  
       environment!  We can make a little progress by using  
       the IH to rewrite the goal... \*)  
    rewrite <- IHl'.  
    (\* ... but now we can't go any further. \*)  
Abort.

A first attempt to make progress would be to prove exactly
the statement that we are missing at this point. But this attempt
will fail because the inductive hypothesis is not general enough.

Theorem [app\_rev\_length\_S\_firsttry](#NatList.app_rev_length_S_firsttry): ∀ [l](#l:80) [n](#n:81),  
  [length](Lists.html#NatList.length) ([rev](Lists.html#NatList.rev) [l](Lists.html#l:80) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)[n](Lists.html#n:81)[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [S](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#S) ([length](Lists.html#NatList.length) ([rev](Lists.html#NatList.rev) [l](Lists.html#l:80))).  
Proof.  
  intros l. induction l as [| m l' IHl'].  
  - (\* l =  \*)  
    intros n. simpl. reflexivity.  
  - (\* l = m:: l' \*)  
    intros n. simpl.  
    (\* IHl' not applicable. \*)  
Abort.

It turns out that the above lemma is more specific than it
needs to be. We can strengthen the lemma to work not only on reversed
lists but on general lists.

Theorem [app\_length\_S](#NatList.app_length_S): ∀ [l](#l:82) [n](#n:83),  
  [length](Lists.html#NatList.length) ([l](Lists.html#l:82) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)[n](Lists.html#n:83)[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [S](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#S) ([length](Lists.html#NatList.length) [l](Lists.html#l:82)).  
Proof.  
  intros l n. induction l as [| m l' IHl'].  
  - (\* l =  \*)  
    simpl. reflexivity.  
  - (\* l = m:: l' \*)  
    simpl.  
    rewrite IHl'.  
    reflexivity.  
Qed.

Now we can complete the original proof.

Theorem [rev\_length](#NatList.rev_length) : ∀ [l](#l:84) : [natlist](Lists.html#NatList.natlist),  
  [length](Lists.html#NatList.length) ([rev](Lists.html#NatList.rev) [l](Lists.html#l:84)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [length](Lists.html#NatList.length) [l](Lists.html#l:84).  
Proof.  
  intros l. induction l as [| n l' IHl'].  
  - (\* l = nil \*)  
    reflexivity.  
  - (\* l = cons \*)  
    simpl.  
    rewrite → [app\_length\_S](Lists.html#NatList.app_length_S).  
    rewrite → IHl'.  
    reflexivity.  
Qed.

Note that the app\_length\_S lemma we proved above is pretty
narrow, requiring that the second list contains only a single element.
We can prove a more general version for any two lists.

Theorem [app\_length](#NatList.app_length) : ∀ [l1](#l<sub>1</sub>:85) [l2](#l<sub>2</sub>:86) : [natlist](Lists.html#NatList.natlist),  
  [length](Lists.html#NatList.length) ([l1](Lists.html#l<sub>1</sub>:85) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [l2](Lists.html#l<sub>2</sub>:86)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [(](Basics.html#0dacc1786c5ba797d47dd85006231633)[length](Lists.html#NatList.length) [l1](Lists.html#l<sub>1</sub>:85)[)](Basics.html#0dacc1786c5ba797d47dd85006231633) [+](Basics.html#0dacc1786c5ba797d47dd85006231633) [(](Basics.html#0dacc1786c5ba797d47dd85006231633)[length](Lists.html#NatList.length) [l2](Lists.html#l<sub>2</sub>:86)[)](Basics.html#0dacc1786c5ba797d47dd85006231633).  
Proof.  
  (\* WORKED IN CLASS \*)  
  intros l1 l2. induction l1 as [| n l1' IHl1'].  
  - (\* l1 = nil \*)  
    reflexivity.  
  - (\* l1 = cons \*)  
    simpl. rewrite → IHl1'. reflexivity. Qed.

For comparison, here are informal proofs of these two theorems:*Theorem*: For all lists l1 and l2,
length (l1 ++ l2) = length l1 + length l2.*Proof*: By induction on l1.

- First, suppose l1 = []. We must show
    
          length ([] ++ l2) = length [] + length l2,
   which follows directly from the definitions of length,
  ++, and plus.
- Next, suppose l1 = n::l1', with
    
          length (l1' ++ l2) = length l1' + length l2.
   We must show
    
          length ((n::l1') ++ l2) = length (n::l1') + length l2.
   This follows directly from the definitions of length and ++
  together with the induction hypothesis. ☐

*Theorem*: For all lists l, length (rev l) = length l.*Proof*: By induction on l.

- First, suppose l = []. We must show
    
            length (rev []) = length [],
   which follows directly from the definitions of length
  and rev.
- Next, suppose l = n::l', with
    
            length (rev l') = length l'.
   We must show
    
            length (rev (n :: l')) = length (n :: l').
   By the definition of rev, this follows from
    
            length ((rev l') ++ [n]) = S (length l')
   which, by the previous lemma, is the same as
    
            length (rev l') + length [n] = S (length l').
   This follows directly from the induction hypothesis and the
  definition of length. ☐

The style of these proofs is rather longwinded and pedantic.
After reading a couple like this, we might find it easier to
follow proofs that give fewer details (which we can easily work
out in our own minds or on scratch paper if necessary) and just
highlight the non-obvious steps. In this more compressed style,
the above proof might look like this:*Theorem*: For all lists l, length (rev l) = length l.*Proof*: First observe, by a straightforward induction on l,
that length (l ++ [n]) = S (length l) for any l. The main
property then follows by another induction on l, using the
observation together with the induction hypothesis in the case
where l = n'::l'. ☐Which style is preferable in a given situation depends on
the sophistication of the expected audience and how similar the
proof at hand is to ones that they will already be familiar with.
The more pedantic style is a good default for our present purposes
because we're trying to be ultra-clear about the details.

## Search

We've seen that proofs can make use of other theorems we've
already proved, e.g., using rewrite. But in order to refer to a
theorem, we need to know its name! Indeed, it is often hard even
to remember what theorems have been proven, much less what they
are called.Rocq's Search command is quite helpful with this.Let's say you've forgotten the name of a theorem about rev. The
command Search rev will cause Rocq to display a list of all
theorems involving rev.

Search [rev](Lists.html#NatList.rev).

Or say you've forgotten the name of the theorem showing that plus
is commutative. You can use a pattern to search for all theorems
involving the equality of two additions.

Search (\_ [+](Basics.html#0dacc1786c5ba797d47dd85006231633) \_ [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) \_ [+](Basics.html#0dacc1786c5ba797d47dd85006231633) \_).

You'll see a lot of results there, nearly all of them from the
standard library. To restrict the results, you can search inside
a particular module:

Search (\_ [+](Basics.html#0dacc1786c5ba797d47dd85006231633) \_ [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) \_ [+](Basics.html#0dacc1786c5ba797d47dd85006231633) \_) inside Induction.

You can also make the search more precise by using variables in
the search pattern instead of wildcards:

Search (?x [+](Basics.html#0dacc1786c5ba797d47dd85006231633) ?y [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) ?y [+](Basics.html#0dacc1786c5ba797d47dd85006231633) ?x).

(The question mark in front of the variable is needed to indicate
that it is a variable in the search pattern, rather than a defined
identifier that is expected to be in scope currently.)Keep Search in mind as you do the following exercises and
throughout the rest of the book; it can save you a lot of time!Your IDE likely has its own functionality to help with searching.
For example, in VSRocq, you can open a tab for performing searches
with Command-Control-K.

## List Exercises, Part 1

#### Exercise: 3 stars, standard (list\_exercises)

More practice with lists:

Theorem [app\_nil\_r](#NatList.app_nil_r) : ∀ [l](#l:87) : [natlist](Lists.html#NatList.natlist),  
  [l](Lists.html#l:87) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [[]](Lists.html#f5cee4f22b9033d1d704f9d537452cd<sub>0</sub>) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [l](Lists.html#l:87).  
Proof.  
  (\* FILL IN HERE \*) Admitted.  

---

Theorem [rev\_app\_distr](#NatList.rev_app_distr): ∀ [l1](#l<sub>1</sub>:88) [l2](#l<sub>2</sub>:89) : [natlist](Lists.html#NatList.natlist),  
  [rev](Lists.html#NatList.rev) ([l1](Lists.html#l<sub>1</sub>:88) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [l2](Lists.html#l<sub>2</sub>:89)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [rev](Lists.html#NatList.rev) [l2](Lists.html#l<sub>2</sub>:89) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [rev](Lists.html#NatList.rev) [l1](Lists.html#l<sub>1</sub>:88).  
Proof.  
  (\* FILL IN HERE \*) Admitted.

An *involution* is a function that is its own inverse. That is,
applying the function twice yield the original input.

Theorem [rev\_involutive](#NatList.rev_involutive) : ∀ [l](#l:90) : [natlist](Lists.html#NatList.natlist),  
  [rev](Lists.html#NatList.rev) ([rev](Lists.html#NatList.rev) [l](Lists.html#l:90)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [l](Lists.html#l:90).  
Proof.  
  (\* FILL IN HERE \*) Admitted.

There is a short solution to the next one. If you find yourself
getting tangled up, step back and try to look for a simpler
way.

Theorem [app\_assoc4](#NatList.app_assoc4) : ∀ [l1](#l<sub>1</sub>:91) [l2](#l<sub>2</sub>:92) [l3](#l<sub>3</sub>:93) [l4](#l<sub>4</sub>:94) : [natlist](Lists.html#NatList.natlist),  
  [l1](Lists.html#l<sub>1</sub>:91) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [(](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>)[l2](Lists.html#l<sub>2</sub>:92) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [(](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>)[l3](Lists.html#l<sub>3</sub>:93) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [l4](Lists.html#l<sub>4</sub>:94)[))](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [((](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>)[l1](Lists.html#l<sub>1</sub>:91) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [l2](Lists.html#l<sub>2</sub>:92)[)](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [l3](Lists.html#l<sub>3</sub>:93)[)](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [l4](Lists.html#l<sub>4</sub>:94).  
Proof.  
  (\* FILL IN HERE \*) Admitted.

An exercise about your implementation of nonzeros:

Lemma [nonzeros\_app](#NatList.nonzeros_app) : ∀ [l1](#l<sub>1</sub>:95) [l2](#l<sub>2</sub>:96) : [natlist](Lists.html#NatList.natlist),  
  [nonzeros](Lists.html#NatList.nonzeros) ([l1](Lists.html#l<sub>1</sub>:95) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [l2](Lists.html#l<sub>2</sub>:96)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [(](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>)[nonzeros](Lists.html#NatList.nonzeros) [l1](Lists.html#l<sub>1</sub>:95)[)](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [++](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>) [(](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>)[nonzeros](Lists.html#NatList.nonzeros) [l2](Lists.html#l<sub>2</sub>:96)[)](Lists.html#9051c98c6b1a5a76d335ab187bb449a<sub>6</sub>).  
Proof.  
  (\* FILL IN HERE \*) Admitted.  
☐

#### Exercise: 2 stars, standard (eqblist)

Fill in the definition of eqblist, which compares
lists of numbers for equality. Prove that eqblist l l
yields true for every list l.

Fixpoint [eqblist](#NatList.eqblist) ([l1](#l<sub>1</sub>:97) [l2](#l<sub>2</sub>:98) : [natlist](Lists.html#NatList.natlist)) : [bool](Basics.html#bool)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_eqblist1](#NatList.test_eqblist1) :  
  ([eqblist](Lists.html#NatList.eqblist) [nil](Lists.html#NatList.nil) [nil](Lists.html#NatList.nil) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [true](Basics.html#true)).  
 (\* FILL IN HERE \*) Admitted.  

---

Example [test\_eqblist2](#NatList.test_eqblist2) :  
  [eqblist](Lists.html#NatList.eqblist) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [true](Basics.html#true).  
(\* FILL IN HERE \*) Admitted.  

---

Example [test\_eqblist3](#NatList.test_eqblist3) :  
  [eqblist](Lists.html#NatList.eqblist) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)3[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)2[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [false](Basics.html#false).  
 (\* FILL IN HERE \*) Admitted.  

---

Theorem [eqblist\_refl](#NatList.eqblist_refl) : ∀ [l](#l:100):[natlist](Lists.html#NatList.natlist),  
  [true](Basics.html#true) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [eqblist](Lists.html#NatList.eqblist) [l](Lists.html#l:100) [l](Lists.html#l:100).  
Proof.  
  (\* FILL IN HERE \*) Admitted.  
☐

## List Exercises, Part 2

Here are a couple of little theorems to prove about your
definitions about bags above.

#### Exercise: 1 star, standard (count\_member\_nonzero)

Theorem [count\_member\_nonzero](#NatList.count_member_nonzero) : ∀ ([s](#s:101) : [bag](Lists.html#NatList.bag)),  
  1 [<=?](Basics.html#0f31f5c1c6b6a21a3a187247222bc9e<sub>4</sub>) [(](Basics.html#0f31f5c1c6b6a21a3a187247222bc9e<sub>4</sub>)[count](Lists.html#NatList.count) 1 (1 [::](Lists.html#NatList.:::x_'::'_x) [s](Lists.html#s:101))[)](Basics.html#0f31f5c1c6b6a21a3a187247222bc9e<sub>4</sub>) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [true](Basics.html#true).  
Proof.  
  (\* FILL IN HERE \*) Admitted.  
☐

The following lemma about leb might help you in the next
exercise (it will also be useful in later chapters).

Theorem [leb\_n\_Sn](#NatList.leb_n_Sn) : ∀ [n](#n:102),  
  [n](Lists.html#n:102) [<=?](Basics.html#0f31f5c1c6b6a21a3a187247222bc9e<sub>4</sub>) [(](Basics.html#0f31f5c1c6b6a21a3a187247222bc9e<sub>4</sub>)[S](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#S) [n](Lists.html#n:102)[)](Basics.html#0f31f5c1c6b6a21a3a187247222bc9e<sub>4</sub>) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [true](Basics.html#true).  
Proof.  
  intros n. induction n as [| n' IHn'].  
  - (\* 0 \*)  
    simpl. reflexivity.  
  - (\* S n' \*)  
    simpl. rewrite IHn'. reflexivity. Qed.

Before doing the next exercise, make sure you've filled in the
definition of remove\_one above. 

#### Exercise: 3 stars, advanced (remove\_does\_not\_increase\_count)

Theorem [remove\_does\_not\_increase\_count](#NatList.remove_does_not_increase_count): ∀ ([s](#s:103) : [bag](Lists.html#NatList.bag)),  
  [(](Basics.html#0f31f5c1c6b6a21a3a187247222bc9e<sub>4</sub>)[count](Lists.html#NatList.count) 0 ([remove\_one](Lists.html#NatList.remove_one) 0 [s](Lists.html#s:103))[)](Basics.html#0f31f5c1c6b6a21a3a187247222bc9e<sub>4</sub>) [<=?](Basics.html#0f31f5c1c6b6a21a3a187247222bc9e<sub>4</sub>) [(](Basics.html#0f31f5c1c6b6a21a3a187247222bc9e<sub>4</sub>)[count](Lists.html#NatList.count) 0 [s](Lists.html#s:103)[)](Basics.html#0f31f5c1c6b6a21a3a187247222bc9e<sub>4</sub>) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [true](Basics.html#true).  
Proof.  
  (\* FILL IN HERE \*) Admitted.  
☐

#### Exercise: 3 stars, standard, optional (bag\_count\_sum)

Write down an interesting theorem bag\_count\_sum about bags
involving the functions count and sum, and prove it using
Rocq. (You may find that the difficulty of the proof depends on
how you defined count!Hint: If you defined count using =? you may find it useful
to know that destruct works on arbitrary expressions, not just
simple identifiers.)

(\* FILL IN HERE \*)  
☐

#### Exercise: 3 stars, advanced (involution\_injective)

Prove that every involution is injective.Involutions were defined above in rev\_involutive. An *injective*
function is one-to-one: it maps distinct inputs to distinct
outputs, without any collisions.

Theorem [involution\_injective](#NatList.involution_injective) : ∀ ([f](#f:104) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat) [→](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#::type_scope:x_'->'_x) [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)),  
    [(](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#::type_scope:x_'->'_x)∀ [n](#n:105) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat), [n](Lists.html#n:105) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [f](Lists.html#f:104) ([f](Lists.html#f:104) [n](Lists.html#n:105))[)](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#::type_scope:x_'->'_x) [→](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#::type_scope:x_'->'_x) [(](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#::type_scope:x_'->'_x)∀ [n1](#n<sub>1</sub>:106) [n2](#n<sub>2</sub>:107) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat), [f](Lists.html#f:104) [n1](Lists.html#n<sub>1</sub>:106) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [f](Lists.html#f:104) [n2](Lists.html#n<sub>2</sub>:107) [→](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#::type_scope:x_'->'_x) [n1](Lists.html#n<sub>1</sub>:106) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [n2](Lists.html#n<sub>2</sub>:107)[)](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#::type_scope:x_'->'_x).  
Proof.  
  (\* FILL IN HERE \*) Admitted.  
☐

#### Exercise: 2 stars, advanced (rev\_injective)

Prove that rev is injective. Do not prove this by induction --
that would be hard. Instead, re-use the same proof technique that
you used for involution\_injective. (But: Don't try to use that
exercise directly as a lemma: the types are not the same!)

Theorem [rev\_injective](#NatList.rev_injective) : ∀ ([l1](#l<sub>1</sub>:108) [l2](#l<sub>2</sub>:109) : [natlist](Lists.html#NatList.natlist)),  
  [rev](Lists.html#NatList.rev) [l1](Lists.html#l<sub>1</sub>:108) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [rev](Lists.html#NatList.rev) [l2](Lists.html#l<sub>2</sub>:109) [→](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#::type_scope:x_'->'_x) [l1](Lists.html#l<sub>1</sub>:108) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [l2](Lists.html#l<sub>2</sub>:109).  
Proof.  
  (\* FILL IN HERE \*) Admitted.  
☐

# Options

Suppose we want to write a function that returns the nth
element of some list. If we give it type nat → natlist → nat,
then we'll have to choose some number to return when the list is
too short...

Fixpoint [nth\_bad](#NatList.nth_bad) ([l](#l:110):[natlist](Lists.html#NatList.natlist)) ([n](#n:111):[nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat) :=  
  match [l](Lists.html#l:110) with  
  | [nil](Lists.html#NatList.nil) ⇒ 42  
  | a [::](Lists.html#NatList.:::x_'::'_x) l' ⇒ match [n](Lists.html#n:111) with  
               | 0 ⇒ a  
               | [S](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#S) n' ⇒ [nth\_bad](Lists.html#nth_bad:112) l' n'  
               end  
  end.

This solution is not so good: If nth\_bad returns 42, we
don't know whether that value actually appears in the input
or whether we gave bad arguments. A better alternative is to change the
return type of nth\_bad to include an error value as a possible
outcome. We call this new type natoption.

Inductive [natoption](#NatList.natoption) : Type :=  
  | [Some](#NatList.Some) ([n](#n:117) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat))  
  | [None](#NatList.None).  

---

(\* Note that we've capitalized the constructor names None and  
   Some, following their definition in Rocq's standard library.  In  
   general, constructor (and variable) names can begin with either  
   capital or lowercase letters. \*)

We can then change the above definition of nth\_bad to
return None when the list is too short and Some a when the
list has enough members and a appears at position n. We call
this new function nth\_error to indicate that it may result in an
error.(As we see here, constructors of inductive definitions are allowed
to be be capitalized.)

Fixpoint [nth\_error](#NatList.nth_error) ([l](#l:118):[natlist](Lists.html#NatList.natlist)) ([n](#n:119):[nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) : [natoption](Lists.html#NatList.natoption) :=  
  match [l](Lists.html#l:118) with  
  | [nil](Lists.html#NatList.nil) ⇒ [None](Lists.html#NatList.None)  
  | a [::](Lists.html#NatList.:::x_'::'_x) l' ⇒ match [n](Lists.html#n:119) with  
               | [O](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#O) ⇒ [Some](Lists.html#NatList.Some) a  
               | [S](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#S) n' ⇒ [nth\_error](Lists.html#nth_error:120) l' n'  
               end  
  end.  

---

Example [test\_nth\_error1](#NatList.test_nth_error1) : [nth\_error](Lists.html#NatList.nth_error) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)6[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)7[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) 0 [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [Some](Lists.html#NatList.Some) 4.  

Proof. reflexivity. Qed.

Example [test\_nth\_error2](#NatList.test_nth_error2) : [nth\_error](Lists.html#NatList.nth_error) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)6[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)7[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) 3 [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [Some](Lists.html#NatList.Some) 7.  

Proof. reflexivity. Qed.

Example [test\_nth\_error3](#NatList.test_nth_error3) : [nth\_error](Lists.html#NatList.nth_error) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)4[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)6[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)7[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) 9 [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [None](Lists.html#NatList.None).  

Proof. reflexivity. Qed.

(In the HTML version, the boilerplate proofs of these
examples are elided. Click on a box if you want to see the
details.)The function below pulls the nat out of a natoption, returning
a supplied default in the None case.

Definition [option\_elim](#NatList.option_elim) ([d](#d:123) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) ([o](#o:124) : [natoption](Lists.html#NatList.natoption)) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat) :=  
  match [o](Lists.html#o:124) with  
  | [Some](Lists.html#NatList.Some) n' ⇒ n'  
  | [None](Lists.html#NatList.None) ⇒ [d](Lists.html#d:123)  
  end.

#### Exercise: 2 stars, standard (hd\_error)

Using the same idea, fix the hd function from earlier so we don't
have to pass a default element for the nil case.

Definition [hd\_error](#NatList.hd_error) ([l](#l:126) : [natlist](Lists.html#NatList.natlist)) : [natoption](Lists.html#NatList.natoption)  
  (\* REPLACE THIS LINE WITH ":= \_your\_definition\_ ." \*). Admitted.  

---

Example [test\_hd\_error1](#NatList.test_hd_error1) : [hd\_error](Lists.html#NatList.hd_error) [[]](Lists.html#f5cee4f22b9033d1d704f9d537452cd<sub>0</sub>) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [None](Lists.html#NatList.None).  
 (\* FILL IN HERE \*) Admitted.  

---

Example [test\_hd\_error2](#NatList.test_hd_error2) : [hd\_error](Lists.html#NatList.hd_error) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)1[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [Some](Lists.html#NatList.Some) 1.  
 (\* FILL IN HERE \*) Admitted.  

---

Example [test\_hd\_error3](#NatList.test_hd_error3) : [hd\_error](Lists.html#NatList.hd_error) [[](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)5[;](Lists.html#62815778618d6f51cd0f9ac90bf0e8be)6[]](Lists.html#62815778618d6f51cd0f9ac90bf0e8be) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [Some](Lists.html#NatList.Some) 5.  
 (\* FILL IN HERE \*) Admitted.  
☐

#### Exercise: 1 star, standard, optional (option\_elim\_hd)

This exercise relates your new hd\_error to the old hd.

Theorem [option\_elim\_hd](#NatList.option_elim_hd) : ∀ ([l](#l:127):[natlist](Lists.html#NatList.natlist)) ([default](#default:128):[nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)),  
  [hd](Lists.html#NatList.hd) [default](Lists.html#default:128) [l](Lists.html#l:127) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [option\_elim](Lists.html#NatList.option_elim) [default](Lists.html#default:128) ([hd\_error](Lists.html#NatList.hd_error) [l](Lists.html#l:127)).  
Proof.  
  (\* FILL IN HERE \*) Admitted.  
☐

End [NatList](Lists.html#NatList).

# Partial Maps

As a final illustration of how data structures can be defined in
Rocq, here is a simple *partial map* data type, analogous to the
map or dictionary data structures found in most programming
languages.First, we define a new inductive datatype id to serve as the
"keys" of our partial maps.

Inductive [id](#id) : Type :=  
  | [Id](#Id) ([n](#n:131) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)).

Internally, an id is just a number. Introducing a separate type
by wrapping each nat with the tag Id makes definitions more
readable and gives us flexibility to change representations later
if we want to.We'll also need an equality test for ids:

Definition [eqb\_id](#eqb_id) ([x1](#x<sub>1</sub>:132) [x2](#x<sub>2</sub>:133) : [id](Lists.html#id)) :=  
  match [x1](Lists.html#x<sub>1</sub>:132), [x2](Lists.html#x<sub>2</sub>:133) with  
  | [Id](Lists.html#Id) n1, [Id](Lists.html#Id) n2 ⇒ n1 [=?](Basics.html#ad2ec4e405f68c46c0a176e3e94ae2e<sub>3</sub>) n2  
  end.

#### Exercise: 1 star, standard (eqb\_id\_refl)

Theorem [eqb\_id\_refl](#eqb_id_refl) : ∀ [x](#x:136), [eqb\_id](Lists.html#eqb_id) [x](Lists.html#x:136) [x](Lists.html#x:136) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [true](Basics.html#true).  
Proof.  
  (\* FILL IN HERE \*) Admitted.  
☐

Now we define the type of partial maps:

Module [PartialMap](#PartialMap).  
Export [NatList](Lists.html#NatList). (\* make the definitions from NatList available here \*)  

---

Inductive [partial\_map](#PartialMap.partial_map) : Type :=  
  | [empty](#PartialMap.empty)  
  | [record](#PartialMap.record) ([i](#i:139) : [id](Lists.html#id)) ([v](#v:140) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)) ([m](#m:141) : [partial\_map](Lists.html#partial_map:137)).

This declaration can be read: "There are two ways to construct a
partial\_map: either using the constructor empty to represent an
empty partial map, or applying the constructor record to
a key, a value, and an existing partial\_map to construct a
partial\_map with an additional key-to-value mapping."The update function overrides the entry for a given key in a
partial map by shadowing it with a new one (or simply adds a new
entry if the given key is not already present).

Definition [update](#PartialMap.update) ([d](#d:142) : [partial\_map](Lists.html#PartialMap.partial_map))  
                  ([x](#x:143) : [id](Lists.html#id)) ([value](#value:144) : [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat))  
                  : [partial\_map](Lists.html#PartialMap.partial_map) :=  
  [record](Lists.html#PartialMap.record) [x](Lists.html#x:143) [value](Lists.html#value:144) [d](Lists.html#d:142).

Last, the find function searches a partial\_map for a given
key. It returns None if the key was not found and Some val if
the key was associated with val. If the same key is mapped to
multiple values, find will return the first one it
encounters.

Fixpoint [find](#PartialMap.find) ([x](#x:145) : [id](Lists.html#id)) ([d](#d:146) : [partial\_map](Lists.html#PartialMap.partial_map)) : [natoption](Lists.html#NatList.natoption) :=  
  match [d](Lists.html#d:146) with  
  | [empty](Lists.html#PartialMap.empty) ⇒ [None](Lists.html#NatList.None)  
  | [record](Lists.html#PartialMap.record) y v d' ⇒ if [eqb\_id](Lists.html#eqb_id) [x](Lists.html#x:145) y  
                     then [Some](Lists.html#NatList.Some) v  
                     else [find](Lists.html#find:147) [x](Lists.html#x:145) d'  
  end.

#### Exercise: 1 star, standard (update\_eq)

Theorem [update\_eq](#PartialMap.update_eq) :  
  ∀ ([d](#d:149) : [partial\_map](Lists.html#PartialMap.partial_map)) ([x](#x:150) : [id](Lists.html#id)) ([v](#v:151): [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)),  
    [find](Lists.html#PartialMap.find) [x](Lists.html#x:150) ([update](Lists.html#PartialMap.update) [d](Lists.html#d:149) [x](Lists.html#x:150) [v](Lists.html#v:151)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [Some](Lists.html#NatList.Some) [v](Lists.html#v:151).  
Proof.  
 (\* FILL IN HERE \*) Admitted.  
☐

#### Exercise: 1 star, standard (update\_neq)

Theorem [update\_neq](#PartialMap.update_neq) :  
  ∀ ([d](#d:152) : [partial\_map](Lists.html#PartialMap.partial_map)) ([x](#x:153) [y](#y:154) : [id](Lists.html#id)) ([o](#o:155): [nat](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Datatypes.html#nat)),  
    [eqb\_id](Lists.html#eqb_id) [x](Lists.html#x:153) [y](Lists.html#y:154) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [false](Basics.html#false) [→](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#::type_scope:x_'->'_x) [find](Lists.html#PartialMap.find) [x](Lists.html#x:153) ([update](Lists.html#PartialMap.update) [d](Lists.html#d:152) [y](Lists.html#y:154) [o](Lists.html#o:155)) [=](https://rocq-prover.org/doc/V9.0.0/corelib//Corelib.Init.Logic.html#6cd0f7b28b6092304087c7049437bb1a) [find](Lists.html#PartialMap.find) [x](Lists.html#x:153) [d](Lists.html#d:152).  
Proof.  
 (\* FILL IN HERE \*) Admitted.  
☐

End [PartialMap](Lists.html#PartialMap).  

---

(\* 2026-08-24 09:55 \*)

---

[Index](coqindex.html)

---

This page has been generated by [coqdoc](http://rocq-prover.org/)
