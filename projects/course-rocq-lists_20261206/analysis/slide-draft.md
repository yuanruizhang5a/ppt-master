# Lists slide draft

The opening cover and outline follow Basics-2. Content slides follow the five HTML sections and four subsections. Code is excerpted from Lists.v, with exercise holes retained. Source line references are shown in slide footers.

Outline: Pairs of Numbers; Lists of Numbers; Reasoning About Lists (Induction on Lists, Search, List Exercises, Part 1, List Exercises, Part 2); Options; Partial Maps.

The plan uses Basics-2 layouts 1, 2, 3, 15, 44 for the cover, outline, explanations, and code. The other Basics-2 pages are omitted. The final deck will be named `Lists.pptx` in `projects/course-rocq`, as specified by build.md.

## 03 · Pairs of Numbers

**Build a pair**

- Import the previous chapter and open the NatList module.
- The pair constructor packages exactly two natural numbers.

```coq
From LF Require Export Induction.
Module NatList.
Inductive natprod : Type :=
  | pair (n1 n2 : nat).
Check (pair 3 5) : natprod.
```

Lists.v, lines 3-20. Reference layout 44.

## 04 · Pairs of Numbers

**Project the two components**

- Pattern matching opens the pair and gives each component a name.
- fst returns the first number, while snd returns the second.

```coq
Definition fst (p : natprod) : nat :=
  match p with
  | pair x y => x
  end.
Definition snd (p : natprod) : nat :=
  match p with
  | pair x y => y
  end.
Compute (fst (pair 3 5)).
```

Lists.v, lines 21-36. Reference layout 15.

## 05 · Pairs of Numbers

**Use familiar pair notation**

- The notation (x,y) stands for pair x y.
- Use the same notation in expressions and patterns.

```coq
Notation "( x , y )" := (pair x y).
Compute (fst (3,5)).
Definition fst' (p : natprod) : nat :=
  match p with
  | (x,y) => x
  end.
Definition swap_pair (p : natprod) : natprod :=
  match p with
  | (x,y) => (y,x)
  end.
```

Lists.v, lines 37-65. Reference layout 15.

## 06 · Pairs of Numbers

**Distinguish pair patterns from simultaneous matches**

- A pair pattern opens one value.
- A simultaneous match examines two separate values.

Lists.v, lines 66-97. Reference layout 3.

## 07 · Pairs of Numbers

**See where computation stops**

- With an explicit pair, reflexivity computes both projections.
- With an unknown p, neither projection can inspect its constructor.

```coq
Theorem surjective_pairing' : forall (n m : nat),
  (n,m) = (fst (n,m), snd (n,m)).
Proof.
  reflexivity. Qed.
Theorem surjective_pairing_stuck : forall (p : natprod),
  p = (fst p, snd p).
Proof.
  simpl.
Abort.
```

Lists.v, lines 98-117. Reference layout 15.

## 08 · Pairs of Numbers

**Expose the pair constructor**

- Use destruct to name the two components of p.
- One constructor gives one subgoal.

```coq
Theorem surjective_pairing : forall (p : natprod),
  p = (fst p, snd p).
Proof.
  intros p. destruct p as [n m]. simpl. reflexivity. Qed.
```

Lists.v, lines 118-129. Reference layout 44.

## 09 · Pairs of Numbers

**Exercises on swapping**

- Compare swapped components with swap_pair.
- The optional exercise asks what fst returns after a swap.

```coq
Theorem snd_fst_is_swap : forall (p : natprod),
  (snd p, fst p) = swap_pair p.
Proof. (* TODO *) Admitted.
Theorem fst_swap_is_snd : forall (p : natprod),
  fst (swap_pair p) = snd p.
Proof. (* TODO *) Admitted.
```

Lists.v, lines 130-144. Reference layout 44.

## 10 · Lists of Numbers

**Build lists from nil and cons**

- nil is empty, and cons adds a head to an existing list.
- The tail is itself a natlist, so any finite list can be built this way.

```coq
Inductive natlist : Type :=
  | nil
  | cons (n : nat) (l : natlist).
Definition mylist := cons 1 (cons 2 (cons 3 nil)).
```

Lists.v, lines 145-158. Reference layout 44.

## 11 · Lists of Numbers

**Read list notation**

- Right associativity makes a :: b :: [] nest to the right.
- Addition binds more tightly than ::, so 1 + 2 :: [3] starts with 3.

```coq
Notation "x :: l" := (cons x l)
                     (at level 60, right associativity).
Notation "[ ]" := nil.
Notation "[ x ; .. ; y ]" := (cons x .. (cons y nil) ..).
Definition mylist1 := 1 :: (2 :: (3 :: nil)).
Definition mylist2 := 1 :: 2 :: 3 :: nil.
Definition mylist3 := [1;2;3].
```

Lists.v, lines 159-208. Reference layout 15.

## 12 · Lists of Numbers

**Repeat a value**

- The number of copies determines the recursion.
- Zero copies yields nil, while a successor adds one more copy.

```coq
Fixpoint repeat (n count : nat) : natlist :=
  match count with
  | O => nil
  | S count' => n :: (repeat n count')
  end.
```

Lists.v, lines 209-222. Reference layout 44.

## 13 · Lists of Numbers

**Count the list cells**

- length returns zero for nil.
- A cons cell adds one to the length of its tail.

```coq
Fixpoint length (l:natlist) : nat :=
  match l with
  | nil => O
  | h :: t => S (length t)
  end.
```

Lists.v, lines 223-233. Reference layout 44.

## 14 · Lists of Numbers

**Append two lists**

- Traverse only the first list.
- At nil, return the second list and preserve its order.

```coq
Fixpoint app (l1 l2 : natlist) : natlist :=
  match l1 with
  | nil => l2
  | h :: t => h :: (app t l2)
  end.
Notation "x ++ y" := (app x y)
                     (right associativity, at level 60).
```

Lists.v, lines 234-257. Reference layout 15.

## 15 · Lists of Numbers

**Read the head and tail**

- hd needs a default value for an empty list.
- tl can return nil for an empty input.

```coq
Definition hd (default : nat) (l : natlist) : nat :=
  match l with
  | nil => default
  | h :: t => h
  end.
Definition tl (l : natlist) : natlist :=
  match l with
  | nil => nil
  | h :: t => t
  end.
```

Lists.v, lines 258-277. Reference layout 15.

## 16 · Lists of Numbers

**Check ordinary and empty inputs**

- Test a nonempty head and tail.
- Also test the fallback value for hd on nil.

```coq
Example test_hd1: hd 0 [1;2;3] = 1.
Proof. reflexivity. Qed.
Example test_hd2: hd 0 [] = 0.
Proof. reflexivity. Qed.
Example test_tl: tl [1;2;3] = [2;3].
Proof. reflexivity. Qed.
```

Lists.v, lines 278-287. Reference layout 44.

## 17 · Lists of Numbers

**Exercise on filtering and counting**

- Remove zeroes or keep only odd members without changing their order.
- Count the odd members using the result of filtering.

```coq
Fixpoint nonzeros (l:natlist) : natlist
  (* TODO *). Admitted.
Example test_nonzeros:
  nonzeros [0;1;0;2;3;0;0] = [1;2;3].
  (* TODO *) Admitted.
Fixpoint oddmembers (l:natlist) : natlist
  (* TODO *). Admitted.
Example test_oddmembers:
  oddmembers [0;1;0;2;3;0;0] = [1;3].
  (* TODO *) Admitted.
Definition countoddmembers (l:natlist) : nat
  (* TODO *). Admitted.
```

Lists.v, lines 288-329. Reference layout 15.

## 18 · Lists of Numbers

**Exercise on interleaving**

- Take elements alternately from the two lists, then keep the leftovers.
- Match both lists together if structural recursion is difficult to express.

```coq
Fixpoint alternate (l1 l2 : natlist) : natlist
  (* TODO *). Admitted.
Example test_alternate1:
  alternate [1;2;3] [4;5;6] = [1;4;2;5;3;6].
  (* TODO *) Admitted.
Example test_alternate2:
  alternate [1] [4;5;6] = [1;4;5;6].
  (* TODO *) Admitted.
Example test_alternate4:
  alternate [] [20;30] = [20;30].
  (* TODO *) Admitted.
```

Lists.v, lines 330-364. Reference layout 15.

## 19 · Lists of Numbers

**Represent bags and count occurrences**

- A bag is a multiset, so order is irrelevant and multiplicity matters.
- Use natlist as the representation and count every matching entry.

```coq
Definition bag := natlist.
Fixpoint count (v : nat) (s : bag) : nat
  (* TODO *). Admitted.
Example test_count1: count 1 [1;2;3;1;4;1] = 3.
 (* TODO *) Admitted.
Example test_count2: count 6 [1;2;3;1;4;1] = 0.
 (* TODO *) Admitted.
```

Lists.v, lines 365-387. Reference layout 15.

## 20 · Lists of Numbers

**Exercise on bag operations**

- Reuse an existing function for bag sum.
- Use add to insert and member to test for a value.

```coq
Definition sum : bag -> bag -> bag
  (* TODO *). Admitted.
Example test_sum1: count 1 (sum [1;2;3] [1;4;1]) = 3.
 (* TODO *) Admitted.
Definition add (v : nat) (s : bag) : bag
  (* TODO *). Admitted.
Fixpoint member (v : nat) (s : bag) : bool
  (* TODO *). Admitted.
Example test_member1: member 1 [1;4;1] = true.
 (* TODO *) Admitted.
```

Lists.v, lines 388-421. Reference layout 15.

## 21 · Lists of Numbers

**Exercise on removing one occurrence**

- Remove at most one matching value.
- Return the original bag when the value is absent.

```coq
Fixpoint remove_one (v : nat) (s : bag) : bag
  (* TODO *). Admitted.
Example test_remove_one1:
  count 5 (remove_one 5 [2;1;5;4;1]) = 0.
  (* TODO *) Admitted.
Example test_remove_one3:
  count 4 (remove_one 5 [2;1;4;5;1;4]) = 2.
  (* TODO *) Admitted.
Example test_remove_one4:
  count 5 (remove_one 5 [2;1;5;4;5;1;4]) = 1.
  (* TODO *) Admitted.
```

Lists.v, lines 422-450. Reference layout 15.

## 22 · Lists of Numbers

**Exercise on removal and inclusion**

- remove_all discards every matching occurrence.
- included must respect how many times each number appears.

```coq
Fixpoint remove_all (v:nat) (s:bag) : bag
  (* TODO *). Admitted.
Example test_remove_all1:  count 5 (remove_all 5 [2;1;5;4;1]) =
  0.
 (* TODO *) Admitted.
Fixpoint included (s1 : bag) (s2 : bag) : bool
  (* TODO *). Admitted.
Example test_included1: included [1;2] [2;1;4;1] = true.
 (* TODO *) Admitted.
Example test_included2: included [1;2;2] [2;1;4;1] = false.
 (* TODO *) Admitted.
```

Lists.v, lines 451-471. Reference layout 15.

## 23 · Lists of Numbers

**Exercise on the effect of adding**

- State how adding an element affects its count.
- Leave the theorem statement and proof as student work.

Lists.v, lines 472-487. Reference layout 3.

## 24 · Reasoning About Lists

**Prove by evaluation**

- Append immediately inspects its first argument.
- An empty first argument lets reflexivity close the goal.

```coq
Theorem nil_app : forall l : natlist,
  [] ++ l = l.
Proof. reflexivity. Qed.
```

Lists.v, lines 488-503. Reference layout 44.

## 25 · Reasoning About Lists

**Prove by cases**

- Split an unknown list into nil and cons.
- The cons branch introduces both a head and a tail.

```coq
Theorem tl_length_pred : forall l:natlist,
  pred (length l) = length (tl l).
Proof.
  intros l. destruct l as [| n l'].
  - reflexivity.
  - reflexivity.  Qed.
```

Lists.v, lines 504-531. Reference layout 44.

## 26 · Reasoning About Lists:Induction on Lists

**Choose the induction hypothesis**

- Prove the property for nil, then for n :: l′ assuming it for l′.
- Each tail is smaller, so the cases cover every finite list.

Lists.v, lines 532-564. Reference layout 3.

## 27 · Reasoning About Lists:Induction on Lists

**Prove append associativity**

- Induct on the argument that append examines first.
- In the cons case, simplify and rewrite using the hypothesis for the tail.

```coq
Theorem app_assoc : forall l1 l2 l3 : natlist,
  (l1 ++ l2) ++ l3 = l1 ++ (l2 ++ l3).
Proof.
  intros l1 l2 l3. induction l1 as [| n l1' IHl1'].
  - reflexivity.
  - simpl. rewrite -> IHl1'. reflexivity.  Qed.
```

Lists.v, lines 565-583. Reference layout 44.

## 28 · Reasoning About Lists:Induction on Lists

**Explain the same proof in words**

- For nil, unfold append on both sides.
- For cons, the heads match and the hypothesis equates the tails.

Lists.v, lines 584-616. Reference layout 3.

## 29 · Reasoning About Lists:Induction on Lists

**Diagnose a hypothesis that is too narrow**

- The original statement repeats the same count twice.
- The step has unequal counts, outside the hypothesis.

```coq
Theorem repeat_double_firsttry : forall c n: nat,
  repeat n c ++ repeat n c = repeat n (c + c).
Proof.
  intros c. induction c as [| c' IHc'].
  - intros n. simpl. reflexivity.
  - intros n. simpl.
Abort.
```

Lists.v, lines 617-641. Reference layout 15.

## 30 · Reasoning About Lists:Induction on Lists

**Generalize the two counts**

- Give the two counts independent names.
- Induct on the first count and rewrite using the more general result.

```coq
Theorem repeat_plus: forall c1 c2 n: nat,
    repeat n c1 ++ repeat n c2 = repeat n (c1 + c2).
Proof.
  intros c1 c2 n.
  induction c1 as [| c1' IHc1'].
  - simpl. reflexivity.
  - simpl.
    rewrite <- IHc1'.
    reflexivity.
  Qed.
```

Lists.v, lines 642-655. Reference layout 15.

## 31 · Reasoning About Lists:Induction on Lists

**Reverse a list**

- Reverse the tail before appending the old head as a singleton.
- Reversing nil yields nil.

```coq
Fixpoint rev (l:natlist) : natlist :=
  match l with
  | nil => nil
  | h :: t => rev t ++ [h]
  end.
```

Lists.v, lines 656-672. Reference layout 44.

## 32 · Reasoning About Lists:Induction on Lists

**Find the missing fact about length**

- The goal is about appending a singleton to the reversed tail.
- The induction hypothesis alone says nothing about length after append.

```coq
Theorem rev_length_firsttry : forall l : natlist,
  length (rev l) = length l.
Proof.
  intros l. induction l as [| n l' IHl'].
  - reflexivity.
  - simpl.
    rewrite <- IHl'.
Abort.
```

Lists.v, lines 673-695. Reference layout 15.

## 33 · Reasoning About Lists:Induction on Lists

**See why a narrow helper still gets stuck**

- A lemma for reversed lists still gives too narrow a hypothesis.
- Look for a statement that describes appending to any list.

```coq
Theorem app_rev_length_S_firsttry: forall l n,
  length (rev l ++ [n]) = S (length (rev l)).
Proof.
  intros l. induction l as [| m l' IHl'].
  - intros n. simpl. reflexivity.
  - intros n. simpl.
Abort.
```

Lists.v, lines 696-710. Reference layout 15.

## 34 · Reasoning About Lists:Induction on Lists

**Prove the singleton append lemma**

- Appending one element increases length by one, regardless of the first list.
- Induct on that first list to expose the recursion of append.

```coq
Theorem app_length_S: forall l n,
  length (l ++ [n]) = S (length l).
Proof.
  intros l n. induction l as [| m l' IHl'].
  - simpl. reflexivity.
  - simpl.
    rewrite IHl'.
    reflexivity.
Qed.
```

Lists.v, lines 711-724. Reference layout 15.

## 35 · Reasoning About Lists:Induction on Lists

**Finish the reverse length proof**

- Simplify rev in the cons case to expose the append.
- Use app_length_S first, then the induction hypothesis for the reversed tail.

```coq
Theorem rev_length : forall l : natlist,
  length (rev l) = length l.
Proof.
  intros l. induction l as [| n l' IHl'].
  - reflexivity.
  - simpl.
    rewrite -> app_length_S.
    rewrite -> IHl'.
    reflexivity.
```

Lists.v, lines 725-740. Reference layout 15.

## 36 · Reasoning About Lists:Induction on Lists

**Compare a general lemma and two proof styles**

- Appending any two lists adds their lengths.
- State intermediate goals or focus on the helper and induction step.

```coq
Theorem app_length : forall l1 l2 : natlist,
  length (l1 ++ l2) = (length l1) + (length l2).
Proof.
  intros l1 l2. induction l1 as [| n l1' IHl1'].
  - reflexivity.
  - simpl. rewrite -> IHl1'. reflexivity.  Qed.
```

Lists.v, lines 741-828. Reference layout 44.

## 37 · Reasoning About Lists:Search

**Find lemmas by shape**

- Search by an identifier, an equality pattern, or a specific module.
- A repeated pattern variable must match the same term.

```coq
Search rev.
Search (_ + _ = _ + _).
Search (_ + _ = _ + _) inside Induction.
Search (?x + ?y = ?y + ?x).
```

Lists.v, lines 829-874. Reference layout 44.

## 38 · Reasoning About Lists:List Exercises, Part 1

**Exercises on append and reverse**

- Start with right identity and reverse over append.
- Reversing twice is an involution, so rev (rev l) must return l.

```coq
Theorem app_nil_r : forall l : natlist,
  l ++ [] = l.
Proof. (* TODO *) Admitted.
Theorem rev_app_distr: forall l1 l2 : natlist,
  rev (l1 ++ l2) = rev l2 ++ rev l1.
Proof. (* TODO *) Admitted.
Theorem rev_involutive : forall l : natlist,
  rev (rev l) = l.
Proof. (* TODO *) Admitted.
```

Lists.v, lines 875-914. Reference layout 15.

## 39 · Reasoning About Lists:List Exercises, Part 1

**Exercises on reassociation and filtering**

- Reassociate four lists with prior results.
- Show that filtering after append matches appending the filtered results.

```coq
Theorem app_assoc4 : forall l1 l2 l3 l4 : natlist,
  l1 ++ (l2 ++ (l3 ++ l4)) = ((l1 ++ l2) ++ l3) ++ l4.
Proof. (* TODO *) Admitted.
Lemma nonzeros_app : forall l1 l2 : natlist,
  nonzeros (l1 ++ l2) = (nonzeros l1) ++ (nonzeros l2).
Proof. (* TODO *) Admitted.
```

Lists.v, lines 902-914. Reference layout 44.

## 40 · Reasoning About Lists:List Exercises, Part 1

**Exercise on boolean list equality**

- Compare list shapes and corresponding elements.
- Prove that each list compares equal to itself.

```coq
Fixpoint eqblist (l1 l2 : natlist) : bool
  (* TODO *). Admitted.
Example test_eqblist1 :
  (eqblist nil nil = true).
 (* TODO *) Admitted.
Example test_eqblist3 :
  eqblist [1;2;3] [1;2;4] = false.
 (* TODO *) Admitted.
Theorem eqblist_refl : forall l:natlist,
  true = eqblist l l.
Proof. (* TODO *) Admitted.
```

Lists.v, lines 915-942. Reference layout 15.

## 41 · Reasoning About Lists:List Exercises, Part 2

**Exercise on counts and a successor bound**

- Adding a value should make its count nonzero.
- The chapter proves n <=? S n for use in later bag reasoning.

```coq
Theorem count_member_nonzero : forall (s : bag),
  1 <=? (count 1 (1 :: s)) = true.
Proof. (* TODO *) Admitted.
Theorem leb_n_Sn : forall n,
  n <=? (S n) = true.
Proof.
  intros n. induction n as [| n' IHn'].
  - simpl.  reflexivity.
  - simpl.  rewrite IHn'.  reflexivity.  Qed.
```

Lists.v, lines 943-968. Reference layout 15.

## 42 · Reasoning About Lists:List Exercises, Part 2

**Exercises on removing and combining bags**

- Removing one occurrence cannot increase the count of 0.
- For the optional exercise, state a property of count and sum and prove it.

```coq
Theorem remove_does_not_increase_count: forall (s : bag),
  (count 0 (remove_one 0 s)) <=? (count 0 s) = true.
Proof. (* TODO *) Admitted.
```

Lists.v, lines 969-990. Reference layout 44.

## 43 · Reasoning About Lists:List Exercises, Part 2

**Exercises on injectivity**

- Apply an involution twice to recover the input.
- Adapt the argument to lists without induction.

```coq
Theorem involution_injective : forall (f : nat -> nat),
    (forall n : nat, n = f (f n)) -> (forall n1 n2 : nat, f n1 =
  f n2 -> n1 = n2).
Proof. (* TODO *) Admitted.
Theorem rev_injective : forall (l1 l2 : natlist),
  rev l1 = rev l2 -> l1 = l2.
Proof. (* TODO *) Admitted.
```

Lists.v, lines 991-1019. Reference layout 15.

## 44 · Options

**See why a numeric sentinel is ambiguous**

- The number 42 can mean either a successful result or an invalid index.
- A separate constructor can represent failure unambiguously.

```coq
Fixpoint nth_bad (l:natlist) (n:nat) : nat :=
  match l with
  | nil => 42
  | a :: l' => match n with
               | 0 => a
               | S n' => nth_bad l' n'
               end
  end.
```

Lists.v, lines 1020-1040. Reference layout 15.

## 45 · Options

**Return success or failure explicitly**

- Use Some for a result and None for an invalid index.
- Zero selects the head, and a successor searches the tail.

```coq
Inductive natoption : Type :=
  | Some (n : nat)
  | None.
Fixpoint nth_error (l:natlist) (n:nat) : natoption :=
  match l with
  | nil => None
  | a :: l' => match n with
               | O => Some a
               | S n' => nth_error l' n'
               end
  end.
```

Lists.v, lines 1041-1068. Reference layout 15.

## 46 · Options

**Test lookups and choose a default**

- Check the first, last, and out-of-range indices.
- Use option_elim when the caller wants to supply a default for None.

```coq
Example test_nth_error1 : nth_error [4;5;6;7] 0 = Some 4.
Proof. reflexivity. Qed.
Example test_nth_error2 : nth_error [4;5;6;7] 3 = Some 7.
Proof. reflexivity. Qed.
Example test_nth_error3 : nth_error [4;5;6;7] 9 = None.
Proof. reflexivity. Qed.
Definition option_elim (d : nat) (o : natoption) : nat :=
  match o with
  | Some n' => n'
  | None => d
  end.
```

Lists.v, lines 1069-1088. Reference layout 15.

## 47 · Options

**Exercises on optional heads**

- hd_error returns Some for a nonempty list and None for nil.
- Compare using option_elim on hd_error with calling hd directly.

```coq
Definition hd_error (l : natlist) : natoption
  (* TODO *). Admitted.
Example test_hd_error1 : hd_error [] = None.
 (* TODO *) Admitted.
Example test_hd_error2 : hd_error [1] = Some 1.
 (* TODO *) Admitted.
Theorem option_elim_hd : forall (l:natlist) (default:nat),
  hd default l = option_elim default (hd_error l).
Proof. (* TODO *) Admitted.
```

Lists.v, lines 1089-1119. Reference layout 15.

## 48 · Partial Maps

**Give map keys a dedicated type**

- Wrap a number in Id to distinguish keys from ordinary naturals.
- Unwrap both keys before comparing their numbers with =?.

```coq
Inductive id : Type :=
  | Id (n : nat).
Definition eqb_id (x1 x2 : id) :=
  match x1, x2 with
  | Id n1, Id n2 => n1 =? n2
  end.
```

Lists.v, lines 1120-1145. Reference layout 44.

## 49 · Partial Maps

**Exercise on key equality**

- Reflexivity of eqb_id reduces to a property of the number inside the key.

```coq
Theorem eqb_id_refl : forall x, eqb_id x x = true.
Proof. (* TODO *) Admitted.
```

Lists.v, lines 1146-1151. Reference layout 44.

## 50 · Partial Maps

**Represent maps as records**

- empty has no entries, and record stores a key and value in front of a map.
- Export NatList to use its definitions in the module.

```coq
Module PartialMap.
Export NatList.
Inductive partial_map : Type :=
  | empty
  | record (i : id) (v : nat) (m : partial_map).
```

Lists.v, lines 1152-1170. Reference layout 44.

## 51 · Partial Maps

**Update by shadowing and search from the front**

- An update adds a new record ahead of any old binding.
- find returns the first matching record, or None if no key matches.

```coq
Definition update (d : partial_map)
                  (x : id) (value : nat)
                  : partial_map :=
  record x value d.
Fixpoint find (x : id) (d : partial_map) : natoption :=
  match d with
  | empty => None
  | record y v d' => if eqb_id x y
                     then Some v
                     else find x d'
  end.
```

Lists.v, lines 1171-1189. Reference layout 15.

## 52 · Partial Maps

**Exercises on reading after update**

- Looking up the updated key returns the new value.
- Looking up a distinct key gives the same result as before.

```coq
Theorem update_eq :
  forall (d : partial_map) (x : id) (v: nat),
    find x (update d x v) = Some v.
Proof. (* TODO *) Admitted.
Theorem update_neq :
  forall (d : partial_map) (x y : id) (o: nat),
    eqb_id x y = false -> find x (update d y o) = find x d.
Proof. (* TODO *) Admitted.
End PartialMap.
```

Lists.v, lines 1190-1207. Reference layout 15.

