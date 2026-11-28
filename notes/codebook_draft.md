# Gold-sample codebook (draft 21, November 5, 2026)

Changes:

- October 13 (draft 2): added D-DYNAMIS.
- October 13 (draft 3), after the first Dioscorides test export:
    - renamed the whole-unit codes so they cannot be confused with units of measure:
      R-UNIT → R-RECIPE, P-UNIT → P-PROBLEM, D-UNIT → D-ENTRY
      (rename in Atlas.ti's Code Manager; existing quotations follow automatically);
    - added Courtney's D-QUANT, D-HAB, D-GEO and D-SIDE, and a new D-COMPOUND;
    - wrote decision rules for PREP / MODE / COMPOUND and for DYNAMIS / USE / SIDE / DESC (section C);
    - D-DESC replaces D-DESCRIPTION as the code name (as used in Atlas.ti).
    - rule 3 (DYNAMIS vs USE) revised to a syntactic criterion.
- October 15 (draft 4), after the Book 5 coding:
    - added Courtney's D-CREATE, D-FALSE and D-ASSAY; D-GRADE adopted October 15 as a script-suggested, hand-verified layer;
    - rules 7 to 10 added (CREATE, DYNAMIS without δύναμις, temperature, overlaps).
- October 16 (draft 5): Galen code names brought into line with Atlas.ti
  (R-AUTH, R-QUANT, R-MODE) and Courtney's R-RATIO, R-DESC, R-GEO, R-DYNAMIS added.
- October 17 (draft 6): added P-GLOSS for suspected later additions in the Hero text (section B).
- October 17 (draft 7): added P-RATIO; P-OBJECT limited to whole objects, with dimension words left to the script (section B).
- October 17 (draft 8), after the first Hero export: P-AUTHORITY renamed P-AUTH (as R-AUTH); added Courtney's P-CROSSREF;
  P-OPERATION spans the whole step; P-CONSTANT narrowed; intermediate results left uncoded (section B).
- October 18 (draft 9): P-OBJECT words classified afterwards as figure / figure named after a thing / thing; no extra code (section B).
- October 20 (draft 10): added P-RULE; P-AUTH span clarified; generality adverbs (ἀεί, καθολικῶς) left to the script; P-CROSSREF limited to pointers outside the current problem (section B).
- October 20 (draft 11): what counts as one problem; several questions and results in one problem (section B).
- October 21 (draft 12): P-RESULT defined by function, not form; it starts at the last γίνονται, with any closing statement included; note on operand-selecting steps such as ἔλαβον τὴν διάμετρον (section B).
- October 27 (draft 13): added R-COMMENT; R-AUTH also inside titles (overlap allowed); class-level proportions in general passages are R-RATIO (section A).
- October 29 (draft 14): prepared states inside an ingredient name stay in R-INGREDIENT; intermediate products (τὸ ὑγρόν) are R-INGREDIENT, split from the verb (section A).
- October 29 (draft 15): added R-TIME for season and duration (section A).
- October 29 (draft 16): R-COMMENT widened to everything on the "text" side; R-TIME covers frequency during making (section A).
- November 2 (draft 17): Metrica: added P-CONSTRUCTION and P-PROOF; letter labels; the synthesis hinge is P-PROCEDURE; no P-OPERATION inside P-PROOF (section B, "Metrica").
- November 3 (draft 18): Metrica: a chapter that holds two propositions is two P-PROBLEM units; both hinges (into the proof, into the numbers) are P-PROCEDURE; conditions without numbers are P-GIVEN; one P-CONSTRUCTION per drawing verb; no P-OBJECT, P-GIVEN or P-OPERATION inside a proof; a procedure described but not performed is P-RULE; choosing an operand (nearest square) is P-OPERATION with a note (section B, "Metrica").
- November 5 (draft 19): Metrica: analysis and synthesis are one unit, lemmas their own; P-RESULT is what answers the P-QUESTION; the ekthesis test; P-CONSTANT for synthesis factors and for approximations inside proofs; appeals to other works are P-AUTH; συνεστάτω is P-CONSTRUCTION (section B, "Metrica").
- November 5 (draft 20): Metrica: where P-OBJECT goes (setting out, question, rules and appeals: yes; inside a proof: no); conditional cuts inside a proof are P-CONSTRUCTION; idealizing remarks are P-RULE; problems with two routes on the same data are split as in the Stereometrica (section B, "Metrica").
- November 5 (draft 21): added P-COMMENT, the Hero counterpart of R-COMMENT; idealizing remarks move from P-RULE to P-COMMENT; Stereometrica I.21.3 (Patricius) recoded from P-GLOSS to P-COMMENT (section B).

Purpose: a small hand-coded sample (roughly 30 + 30 + 25 units) against which the
automatic extraction is measured. Code the Greek text itself: select the exact
span and attach the code. Mark only what the text says (the emic layer); modern
interpretation goes in a separate code group (the etic layer), following Staub
et al. 2016.

General rules

- One unit = one recipe / one problem / one Dioscorides chapter. Code the whole
  unit with its unit code (R-RECIPE, P-PROBLEM, D-ENTRY) first, then the parts.
  The unit code is never combined with another code on the same quotation.
- Select the shortest span that carries the information (the noun phrase, not
  the whole clause), except where noted. When one phrase holds two kinds of
  information (μετ᾿ ὄξους πινόμεναι = vehicle + mode), split it into two quotations.
- Code each stretch of text once per code: no duplicate quotations of the same words.
- When unsure, code it and add an Atlas.ti comment; doubtful cases are useful data.
- Do not code the apparatus or editorial notes. Bare digits in the Dioscorides
  text (1, 2, 3 …) are Wellmann's chapter and section numbers: leave them out of
  quotations.

## A. Recipes (Galen, *De comp. med. per genera*)

| Code | What to select | Example |
|---|---|---|
| R-RECIPE | the whole recipe, title to last instruction | |
| R-CLASS | name of a class of remedies that covers several recipes (Galen's γένη), including subclasses | αἱ κιρραί ; τῶν ἱερῶν ὀνομαζομένων |
| R-TITLE | name or heading of one recipe | ἄλλη κεφαλική ; ἡ διὰ δικτάμνου ; Μοσχίωνος καταγματική |
| R-AUTH | named source, inventor or user, including Galen himself | ἡ Ἀνδρομάχου ; ᾗ τε ἐγὼ χρῶμαι |
| R-INGREDIENT | substance name only, without quantity | λεπίδος ἐρυθροῦ χαλκοῦ |
| R-QUANT | amount, exact or approximate | δραχ. κε΄ ; τὸ ἀρκοῦν |
| R-PREP | each preparation step (verb + object) | λειώσας ; ἕψε ἐν ὕδατι |
| R-MODE | how and where it is applied or taken (parallel to D-MODE) | ἐπιτίθει ; ἔμμοτον ἐπιτιθέμενον |
| R-TARGET | each condition, body part or kind of patient the remedy acts on; the Galen counterpart of D-USE | πρὸς τὰ ἕλκη ; ἔναιμα τραύματα κολλᾷ |
| R-CLAIM | the evaluative or rhetorical marker of efficacy or experience, not the condition itself | ῥᾳδίως ; θαυμαστὸν ὅπως ; ἐπιτετευγμένον ; ἐχρησάμην |
| R-VARIANT | a reading reported from another copy or author | οἱ δὲ δραχ. ιη΄ ; ἐν ἄλλῳ ἀντιγράφῳ |
| R-RATIO | a proportion stated for a class rather than a recipe | λίτραν … ἐλαίου … εἰς λίτρας λιθαργύρου |
| R-COMMENT | Galen's own discourse on the "text" side rather than the "making" side: how recipes are written, transmitted, named, measured or compared | οὐχ ἁπλῶς κηροῦ γράψας (15.21) ; ἡ δὲ μνᾶ ἐπὶ τούτου τοῦ φαρμάκου ἔχει ὁλκὰς ρξ΄ (17.10) ; Ὀνομάζειν εἰώθασι κεφαλικὰς ἐμπλάστρους (18.1) |
| R-TIME | when, how long or how often a step of making is done: season, weather, duration, frequency | ἐν τοῖς ὑπὸ κύνα καύμασιν ; ἐφ’ ἡμέρας κ΄ ; κίνει δὶς τῆς ἡμέρας → δὶς τῆς ἡμέρας ; θέρους |
| R-DESC, R-GEO, R-DYNAMIS | as D-DESC, D-GEO, D-DYNAMIS, where Galen describes a substance, its origin or its power | στύφειν (13.2) |

Galen rules (October 15):

- **CLASS vs TITLE.** R-CLASS names a group (usually plural or generic: αἱ
  μήλιναι, αἱ κιρραί, ἐπουλωτικαί, the "sacred" ones); R-TITLE names one recipe
  (ἡ διὰ δικτάμνου, Ἶσις, ἄλλη Εὐφράνορος). A title that contains a class word
  (καταγματικὴ Ἀνδρομάχου) is coded R-TITLE only; the script extracts the class
  word from it. Subclasses are R-CLASS too; their place in the hierarchy is
  reconstructed from context, not coded.
- **Nested quantities.** When Greek word order wraps a quantity round its
  ingredient (εἰς λίτρας λιθαργύρου τὴν σταθμικήν), code the whole phrase
  R-QUANTITY and the ingredient inside it R-INGREDIENT. This is the one allowed
  overlap besides the unit codes.
- **TARGET vs CLAIM.** Split them: the condition is TARGET, the praise is
  CLAIM. In 12.9, ἔναιμα τραύματα κολλᾷ (TARGET) ῥᾳδίως (CLAIM) … θαυμαστὸν
  ὅπως (CLAIM) πέττει τὰ δυσιατότατα τῶν ἑλκῶν (TARGET). Kinds of patient
  (ἐπὶ τῶν σκληρῶν σωμάτων) are TARGET.
- **Every mention of an ingredient** inside a recipe is coded R-INGREDIENT,
  in the list and again in the procedure. In the procedure, split the step:
  the verb (with its adverbs) is R-PREP, the substance is R-INGREDIENT
  (τὸν δὲ κηρὸν = INGREDIENT, κατακλάσας = PREP). Group words (τὰ τηκτά, τὰ
  ξηρά, τὰ μεταλλικά, τὰ λεανθέντα) are R-INGREDIENT too; the script resolves
  them. The script links later mentions to the list entry, which gives the
  order in which ingredients are added.
- **Prepared states (October 29).** A participle or adjective that names the
  state a substance comes in (ἰοῦ ξυστοῦ, καδμείας κεκαυμένης, χαλκίτεως ὀπτῆς,
  μυελοῦ ἐλαφείου κατειργασμένου) stays inside the R-INGREDIENT span: it names
  a stock form of the drug, not a step of this recipe. The script reads the state
  off the span. R-PREP is for steps the instructions tell you to perform
  (λειώσας, ἕψε, κόψαντες).
- **Intermediate products (October 29).** When a step makes something that is used
  later (17.21: the herbs boiled in vinegar, τὸ ὑγρὸν ἐκθλίψοντες, χρώμεθα …),
  split it as any procedure step: the product (τὸ ὑγρόν) is R-INGREDIENT, the
  verb (ἐκθλίψοντες) R-PREP, and the use (χρώμεθα πρὸς τὴν τοῦ φαρμάκου
  σκευασίαν) a further R-PREP. The script treats the product like a group word
  (τὰ τηκτά) and links it to what went into it.
- **Time and season (October 29).** The verb stays R-PREP (τοῦτο ποίει; ἐῶμεν);
  the season or duration is R-TIME (ἐν τοῖς ὑπὸ κύνα καύμασιν; ἐφ’ ἡμέρας κ΄).
  Seasonal quantities are split the same way: ἐλαίου = R-INGREDIENT, θέρους and
  χειμῶνος = R-TIME, each amount = R-QUANT. An end point judged by the senses
  (ἕψε μέχρις ἀμολύντου, "until it no longer stains") stays inside the R-PREP;
  the script finds μέχρι(ς).
- **Text side and making side (October 27, widened October 29).** R-COMMENT
  takes everything Galen says about the text rather than the making: how a
  source wrote a recipe (15.21–22: Heras wrote "white wax", Andromachus did not),
  how remedies are named (18.1–3), units defined for one drug (17.10), comparisons
  of versions (17.8). Verbs of writing or adding words (γράψας, προσθεῖναι) are
  not R-PREP. R-AUTH, R-VARIANT, R-CLASS and R-CLAIM may sit inside an
  R-COMMENT span (overlap allowed), and ingredient names inside it keep
  R-INGREDIENT, so a remark can be checked against the recipe it concerns.
  The making side ends where use begins (καὶ ἐπὶ τῆς χρείας, 19.8): after that,
  R-MODE.
- **Authors in titles (October 27).** Code the name R-AUTH even inside an
  R-TITLE (Ἀνδρομάχου πανάκεια; Λευκὴ δι’ οἴνου, Πουπλίου). This overlap is
  allowed, like nested quantities.
- **Class-level proportions (October 27).** In general passages, a stated
  amount for a group of substances (τῶν στυφόντων φαρμάκων ὀλίγον, 16.2) is
  R-RATIO; group names there (τὰ στύφοντα) stay uncoded, or R-DYNAMIS where the
  power is the point.
- **Where to code ingredients.** R-INGREDIENT and R-QUANT only inside a
  recipe (an R-RECIPE span), including recipes Galen gives in prose (12.6–12.13).
  Substances named in general discussion of a class (12.2) are not coded.

## B. Problems (Hero, *Stereometrica*)

| Code | What to select | Example |
|---|---|---|
| P-PROBLEM | the whole problem | |
| P-OBJECT | the whole thing measured, as named (not its parts) | κολυμβήθρα ; σφαῖρα |
| P-GIVEN | each datum with its number and unit | τὸ μῆκος ποδῶν κε |
| P-QUESTION | what is to be found, including the quantity sought | εὑρεῖν τὸ στερεόν ; τὴν δὲ ἐπιφάνειαν εὑρήσομεν |
| P-PROCEDURE | the procedure marker | ποιῶ οὕτως ; ποίει οὕτως |
| P-OPERATION | each arithmetical step, operator and operand together | ταῦτα ἐφ᾿ ἑαυτά ; ταῦτα ἐπὶ τὰ ια ; ταῦτα δεκάκις καὶ ἅπαξ |
| P-CONSTANT | a fixed factor that does not come from the data | τὰ ια ; τὸ ιδ´ ; τὸ ∠ʹ ϛʹ |
| P-RATIO | a stated relation between magnitudes or figures | ὁ κύλινδρος … ἡμιόλιός ἐστι τῆς σφαίρας ; ια κύβοι … ἴσοι γίνονται κα σφαίραις |
| P-RESULT | the final answer, from the last γίνονται, whatever its form | γίνονται τπε. τοσούτων ἔσται ποδῶν τὸ στερεὸν τοῦ κώνου ; γίνονται ξ ηʹ λβʹ |
| P-AUTH | the appeal itself: who or what is cited, and the verb of showing, not what is shown | Ἀρχιμήδης ἐν τοῖς Περὶ σφαίρας καὶ κυλίνδρου δείκνυσιν ; δέδεικται γὰρ ἐν τῇ στοιχειώσει Εὐκλείδου |
| P-MEASURE | measures other than feet | κεράμια ; δάκτυλοι |
| P-RULE | a general statement of method, without the numbers of a worked case | τὰ συναγόμενα παρὰ τὸν μβ μερίζοντες ; μέτρησον κατὰ τὴν προγεγραμμένην μέθοδον τῆς σφαίρας χωρὶς τοῦ πάχους τῶν τοίχων |
| P-CROSSREF | reference to another problem, table or diagram in the collection | ἀπὸ τοῦ ὑποκειμένου ὑποδείγματος τῶν κύκλων |
| P-GLOSS | words you suspect were added by a later reader | ἤτοι τὸ βάθος |
| P-COMMENT | the author's own remarks about methods, numbers and sources rather than the measuring itself: evaluating, diagnosing, explaining a choice, reporting what others did | ἀλλʼ ἐπεὶ οὗτοι οἱ ἀριθμοὶ πρὸς τὰς μετρήσεις οὐκ εὐθετοῦσι … (Metr. I.26) ; οἱ μὲν ἀρχαῖοι ἀμελέστερον ἐμέτρουν … (I.30) ; τοῦ αὐτοῦ Πατρικίου διόρθωσις· οἱ γὰρ ἀρχαῖοι τὰς δύο διαμέτρους οὐκ ἔμιξαν (Stereom. I.21.3) |
| P-CONSTRUCTION | (Metrica) the drawing acts: lines drawn, figures completed, perpendiculars dropped | ἤχθω κάθετος ἡ ΑΕ ; ἀναγεγράφθω ἀπὸ τῆς ΑΒ τετράγωνον |
| P-PROOF | (Metrica) the geometrical argument, from its opening ἐπεί / γάρ to its last ἄρα | ἐπεὶ πᾶν παραλληλόγραμμον ὀρθογώνιον … ὁ αὐτὸς ἁρμόσει λόγος |

Text: data/derived/stereometrica_for_atlas.txt (one paragraph per section,
labelled [I.3.1]; ⟦CM⟧ etc. are Heiberg's marginal sigla, ⟦s⟧ marks text printed
from S as a separate version, ⟦H.88⟧ Heiberg's pages). Leave the markers out of
quotations where you can; select through them where you can't.

Sample (October 16), 24 problems, chosen to cover the witness groups:

- printed in two versions, code both: I.12, I.25, I.42, I.30 (CM and SV)
- book I, CM block: I.1, I.2, I.4, I.13, I.21
- book I, S only: I.55, I.57, I.60, I.63, I.65
- book II, practical objects: II.4, II.5, II.6, II.7, II.11, II.14, II.18, II.22, II.23, II.60
  (II.11 and II.60 have no second version: their ⟦s⟧ falls after a page break)

What counts as one problem. Code one P-PROBLEM for each stretch of text that sets
or resumes a task, usually a section (and each version separately where S is
printed beside CM). The chapter number groups the sections of one setup, so the
script can count problems by setup (chapter) or by question (P-PROBLEM).
- Several quantities asked for in the same task stay one P-PROBLEM: give each
  its own P-QUESTION, and each answer the text states its own P-RESULT
  (I.30, SV: "to find its perpendicular and its solid").
- A quantity computed on the way but not asked for is intermediate: no
  P-RESULT, even when the text closes it with "so much is …" (the cylinder in
  I.13.1; the perpendicular in the CM version of I.30).
- A new section that takes up the same object with a new question is a new
  P-PROBLEM (I.2.2, I.21.2, II.5.2); it is linked to the earlier one by its
  chapter number, not by P-CROSSREF.

P-OPERATION: select the whole step, operator and operand together, whether or
not there is a verb: ταῦτα ἐπὶ τὰ ια ; ταῦτα δεκάκις καὶ ἅπαξ ; ταῦτα ἀνάλυσον
παρὰ τὰ κα ; λαβεῖν τὸ ∠ʹ ϛʹ. Do not code a bare ἐπί or λαβεῖν on its own. One
step, one quotation, so that steps can be counted the same way however they are
worded; the script classifies the operator from the span. Stop before γίνονται.
Taking a square root is an operation too, though it is phrased as a result:
ὧν πλευρὰ τετράγωνος γίνεται ϛ ("whose square side is 6"). Code ὧν πλευρὰ
τετράγωνος as P-OPERATION and stop before γίνεται.
Unusual case: ἔλαβον τοῦ κύκλου τὴν διάμετρον (I.13.1, "I took the diameter of
the circle") names the operand the next step starts from, with no operator. It is
coded P-OPERATION so that it is not left uncoded, with an Atlas.ti comment
"unusual: selects the operand". Leave it out of step counts.
A value stated without its operation (an area "following the circles written
above", I.15.1) is not a P-OPERATION: there is no operator in the text. Code the
pointer as P-CROSSREF if there is one, and leave the value uncoded; the script
reads it as the new starting point and lists such delegated steps.

Intermediate results (γίνονται μθ) need no code: the script finds γίνονται plus
a numeral and pairs it with the step before it, which is how the arithmetic is
checked. Code only the final answer, as P-RESULT.

P-RESULT: the answer to the problem, whatever its form. Many problems (especially
in Stereometrica Book II) end with the bare figure (γίνονται ξ ηʹ λβʹ, II.14) rather than a
closing statement (τοσούτων ποδῶν ἐστι τὸ στερεόν); the bare figure is still the
P-RESULT. Start the span at the last γίνονται (the step before it stays a
P-OPERATION, which stops before γίνονται) and run to the end of the answer,
including any closing statement. Where the text gives the answer without
γίνονται (εἰσὶ δὲ πόδες …, I.1.1; οἱ λοιποὶ πόδες …, I.60.1; a rule's "and you
will have the solid", II.60.6), code the answer as it stands. The script sorts
results into formal and bare, so there is no separate code for closing
statements.

P-CONSTANT: a number that does not come from this problem's data and would be
the same in any problem of the type (11, 14, 21, ½ ⅙). The given dimensions
and numbers derived from them (the diameter 10 in I.1, the diameter 7 worked
out in I.2) are data, not constants, and need no code: the script reads every
numeral. A constant is usually inside a P-OPERATION; code it there as well
(nesting is fine). A constant hidden in an adverb (δεκάκις καὶ ἅπαξ = 11 times;
ἑνδεκάκις) takes both codes on the same words.

P-RULE: a general statement of how to measure something, without the numbers of
a worked case. It often comes before οἷον ἔστω ("for example, let …") and the
example (I.55, I.56), and can make up a whole section (I.21.2). It can overlap a
P-CROSSREF when the rule points back to an earlier method. Do not code single
adverbs of generality (ἀεί, καθολικῶς) inside a worked step: the script finds
those and attaches them to the step they qualify.
The steps of a rule are still coded P-OPERATION inside the P-RULE span (I.21.2,
II.60.6), so a rule and its worked example can be compared step by step. A
justification of why a method works (every prism is half of the solid, every
cone a third of the cylinder) is P-RATIO, not P-RULE.

P-CROSSREF: a pointer to something elsewhere in the collection (an earlier
problem, a table, an example "set out above" or "below"). Select the pointer
phrase only.
Continuations of the same problem (II.5.2 "now let the floor of the pool also
be found", I.2.2, I.13.2) are not P-CROSSREF: the section numbering already ties
them to the problem, and the script finds results carried over from the
previous section (τοῖς ρκ). Use P-CROSSREF only for links outside the current
problem.

P-AUTH: select from the name (or the impersonal verb) to the verb of showing,
including the work cited, and stop before ὅτι. What is shown goes in the code that
fits it (usually P-RATIO). Appeals without a name count too (δέδεικται, δείκνυται,
οἱ ἀρχαῖοι), so do not reduce the span to the name alone.

P-RATIO vs P-CONSTANT: P-RATIO is the stated relation ("the cylinder is one and a
half times the sphere"); P-CONSTANT is the number that puts a relation to work in
the calculation (τὸ ∠ʹ ϛʹ, i.e. 2/3; ἐνδεκάκις κα΄). Code both where both occur,
so we can count which constants come with a justification and which are bare.
A ratio inside an appeal to authority takes both codes: P-AUTH on
Ἀρχιμήδης … δείκνυσιν, P-RATIO on the ὅτι clause (I.1.1). A ratio given without
a named authority (κατὰ τὸν αὐτὸν λόγον δείκνυται, I.1.2) is still P-RATIO.
(Not the same as Galen's R-RATIO, which is a proportion among ingredients.)

P-OBJECT is for whole objects only (sphere, cistern, theatre), so that we can
count which objects are measured. Do not code parts and dimensions (διάμετρος,
περίμετρος, ὕψος, μῆκος, πλάτος, βάθος, βάσις, πλευρά, κάθετος …): they sit inside
P-GIVEN and P-OPERATION and the script extracts them from a word list. If a part
is named with a word or phrase outside that list, add a comment to the quotation
so the list can be extended.

Real-world objects: no separate code. After coding, the script lists every word
coded P-OBJECT once, and each is classified in a spreadsheet as
  figure (σφαῖρα, κῶνος, πυραμίς),
  figure named after a thing (πιθοειδὲς σχῆμα, II.22), or
  thing (κίων, κολυμβήθρα, φρέαρ, θέατρον, κοῦππα, σκούτλη).
The classes are then compared with signs of practical framing that are already
coded or found by the script: practical units (P-MEASURE), practical questions
(P-QUESTION: how many men, how many keramia), materials and construction, and the
opening formula (ἔστω … καὶ ἐχέτω vs. a genitive absolute with δοθείσης).

P-GLOSS is a flag, not a verdict. Use it for words that look like a later reader's
addition rather than part of the problem: "that is…" clauses (ἤτοι, τουτέστι),
explanations of a term or unit, and remarks that step outside the problem (the
"fingers" sentence in I.4.1). Select only the suspect words, and code them for
their content as well if they have one (a gloss can also be a P-OPERATION).
In the quotation's comment, give your reason in a few words, and write "doubt"
if you are unsure, so the flags can be sorted later. Do not code Heiberg's own
deletions and brackets: the script takes those from his apparatus and sets them
beside your flags.

Numbers need no separate code: the script converts every Greek numeral inside
P-GIVEN, P-OPERATION and P-RESULT.

### Metrica (Hero, *Metrica*, ed. Schöne)

Text: data/derived/metrica_for_atlas.txt (one paragraph per chapter, [I.1];
⟦fol.n⟧ folios of the Constantinople codex, ⟦Sch.n⟧ Schöne's pages). The
Stereometrica codes all apply; two are added for the geometrical parts.

How the codes map onto the parts of a proposition (Proclus; Netz, *Shaping of
Deduction*, "A specimen of Greek mathematics"):

| Part | Code here | Note |
|---|---|---|
| protasis (enunciation) | none | Hero's problems start with the particular case (ἔστω …); a general statement before it is P-RULE (I.8) |
| ekthesis (setting out) | P-OBJECT + P-GIVEN | with the letter labels (below) |
| diorismos (what is required) | P-QUESTION | εὑρεῖν αὐτοῦ τὸ ἐμβαδόν |
| kataskeue (construction) | P-CONSTRUCTION | |
| apodeixis (proof), including analysis | P-PROOF | the "given" chains of I.17 ff. are P-PROOF too |
| hinge to the numbers | P-PROCEDURE | συντεθήσεται δὴ οὕτως, like ποιῶ οὕτως |
| synthesis (the numbers) | P-OPERATION, P-RESULT | as in the Stereometrica |
| sumperasma (conclusion) | P-RESULT, or P-RULE | numerical answer = P-RESULT; a return to the general case (κἂν τετράγωνον δὲ ᾖ τὸ χωρίον, ὁ αὐτὸς ἁρμόσει λόγος, I.1) = P-RULE |

Letter labels. The first naming of a figure with its letters belongs to
P-OBJECT (χωρίον ἑτερόμηκες ⟨τὸ ΑΒΓΔ⟩). A label that picks out a part to give it
a value belongs to the P-GIVEN (τὴν μὲν ΑΒ μονάδων ε). Labels need no code of
their own: the script extracts every letter group and tracks where each is
introduced and reused.

No P-OPERATION inside P-PROOF. P-OPERATION is a computation on numbers that the
text actually performs (operator and numeral operand). Steps of the argument
are not operations, even when they talk about units or imply arithmetic:
⟨ἐὰν γὰρ ἑκατέρα πλευρὰ⟩ διαιρεθῇ ἡ μὲν ΑΒ εἰς τὰς μονάδας ε (I.1) divides a
line, it does not compute 5 × 3. Such conditional drawing acts inside a proof
take P-CONSTRUCTION nested in P-PROOF, so that constructions can be counted
wherever they stand.

P-RESULT inside P-PROOF. Where the answer is stated within the argument (I.1:
τὸ ἐμβαδὸν τοῦ ἑτερομήκους ἔσται μονάδων ιε), code it P-RESULT there, nested in
P-PROOF; the draft 12 rule (code the answer as it stands when there is no
γίνονται) applies.

P-PROOF spans the whole argument; its single assertions (Netz's numbered steps)
need no codes. The script can split a proof at ἐπεί, γάρ, ἄρα, ὥστε and count
steps if we want that comparison with the operation counts.

Two propositions in one chapter (draft 18; I.8). When a chapter gives a method
with its own example and then a proof with a new synthesis ("ἡ δὲ γεωμετρικὴ
τούτου ἀπόδειξίς ἐστιν ἥδε"), code two P-PROBLEM units (I.8a, I.8b), as with
the two-version problems of the Stereometrica. The pointer that joins them
(τούτου) is P-CROSSREF.

Hinges. Both the turn into the proof (ἡ δὲ γεωμετρικὴ … ἀπόδειξίς ἐστιν ἥδε)
and the turn into the numbers (συντεθήσεται δὴ οὕτως; ἡ δὲ μέθοδός ἐστιν αὕτη)
are P-PROCEDURE. A procedure marker that carries a justification keeps only the
hinge (ληψόμεθα … τὴν πλευρὰν οὕτως, not the ἐπεί clause before it).

Givens without numbers. Conditions the argument uses (ὀρθὴν ἔχον τὴν πρὸς τῷ Β
γωνίαν; ἔστω ἑκάστη τῶν ΑΒ, ΒΓ, ΓΑ δοθεῖσα) are P-GIVEN, one span per clause.
New numbers in a synthesis (I.8b: 13, 14, 15) are P-GIVEN too.

Inside a proof. Only P-CONSTRUCTION and P-RESULT (and P-CROSSREF, P-AUTH) nest
in P-PROOF. No P-OBJECT for auxiliary figures (the inscribed circle ΔΕΖ), no
P-GIVEN for named magnitudes (τὸ ὑπὸ ΒΓ ΕΗ), no P-OPERATION for geometrical
products (τὸ ἀπὸ τῆς ΓΘ ἐπὶ τὸ ἀπὸ τῆς ΕΗ): the script tracks letter labels.

Constructions. One P-CONSTRUCTION per drawing verb, whatever the number of
lines it governs (καὶ ἐπεζεύχθωσαν αἱ ΑΗ, ΒΗ, ΓΗ, ΔΗ, ΕΗ, ΖΗ = one span).

Described but not performed. A procedure the text describes without carrying
it out (I.8: ἐὰν δὲ βουλώμεθα … πολλῷ ἐλάττονα τοῦ λϛ΄ τὴν διαφορὰν
γιγνομένην) is one P-RULE, with no P-OPERATION or P-RESULT inside it.

Choosing an operand. A step that picks a number by judgment rather than from
the data or by computation (ὁ συνεγγίζων τῷ ψκ τετράγωνός ἐστιν ὁ ψκθ) is
P-OPERATION with the note "selects operand", like I.13.1 in the Stereometrica;
it is left out of step counts. Approximate results (ἔγγιστα) are P-RESULT; the
checker allows for the approximation.

Analysis and synthesis (draft 19; I.17 ff.). An analysis ("δοθὲν ἄρα …") and
the synthesis that follows it with the same data (συντεθήσεται δὲ ἀκολούθως
τῇ ἀναλύσει) are one P-PROBLEM. A lemma (Λῆμμα) is a separate proposition and
its own P-PROBLEM. Two units are coded where the chapter holds two
propositions with different data (I.8), or two routes to the same object
(II.11, draft 20); never for an analysis and its own synthesis.

What counts as P-RESULT. P-RESULT is what answers the P-QUESTION. In an
analysis, "δοθὲν ἄρα ἐστὶ τὸ ἐμβαδόν" shows that the area can be found, not
what it is: leave it uncoded inside the P-PROOF. In a theorem or lemma
(δεῖξαι ὅτι …, or an enunciation in ἐάν form), the proved statement is what was
asked, so its final statement is P-RESULT (I.17 lemma; I.19 lemma: τῆς ΒΓ ἄρα
πρὸς ΔΑ λόγος ἐστὶν, ὃν ἔχει τὰ η πρὸς ζ). A general enunciation (protasis) is
P-RULE.

Setting out or constructing? The test is not the verb. What the question or
enunciation already names, made concrete with letters, is setting out
(P-OBJECT, P-GIVEN: ἔστω γὰρ κύκλος ὁ ΒΓ περὶ κέντρον τὸ Α in the I.19 lemma,
because the enunciation speaks of a circle). What is added so that the argument
can work is P-CONSTRUCTION, usually a perfect imperative (ἤχθω, ἐπεζεύχθω,
ἐκβεβλήσθω, ἐγγεγράφθω, περιγεγράφθω, ἐνηρμόσθω, εἰλήφθω τὸ κέντρον). A
construction made inside the proof (συνεστάτω αὐτῇ ἴση ἡ ὑπὸ ΚΔΜ, I.21, I.23,
I.25) is P-CONSTRUCTION nested in P-PROOF.

P-CONSTANT in the Metrica. "Not from the data" means not from the problem's
givens. A ratio proved earlier in the same chapter (I.17: 16 : 3) is still a
constant when the synthesis uses it (λαβὲ γ/ιϛ). Code:
- in the synthesis, every factor that is not a given or an earlier result
  (I.20 μγ and ιβ΄; I.21 κθ and ἕκτον; I.22 να and η΄; I.23 ιε and ἥμισυ;
  I.24 ξϛ and ἕβδομον; I.25 με and τέταρτον), as in the Stereometrica (ια, ιδ΄);
- inside a proof, only numerical approximations that stand in for an
  irrational ratio, usually marked ὡς ἔγγιστα or σύνεγγυς, one span per
  ratio (I.18 ὁ πα πρὸς ιϛ for 5; I.19 lemma μθ πρὸς ιϛ for 3; I.21 ὃν ιζ πρὸς
  ιβ for √2; I.20 ιδ γ΄ πρὸς ζ; I.25 ζ πρὸς δ and η πρὸς ζ).
Angles (δύο πέμπτων ὀρθῆς, ἕκτου ὀρθῆς) and exact relations of parts (τὸ ΖΗΞ
τρίγωνον δύο ἑνδέκατα τοῦ ἑνδεκαγώνου) are geometry, not constants: no code.

Appeals to other works. "δέδεικται δὲ ἐν τοῖς περὶ τῶν ἐν κύκλῳ εὐθειῶν"
(I.22, I.24; Schöne: Hipparchus' books on chords) is P-AUTH, like δέδεικται
γὰρ ἐν τῇ στοιχειώσει Εὐκλείδου in the Stereometrica. The approximate ratio it
supplies is P-CONSTANT. P-CROSSREF stays for links within the collection (ὡς
ἐμάθομεν, ὡς ἐπάνω δέδεικται, τούτου).

Where P-OBJECT goes (draft 20). Code objects at occurrence level, as in
Stereometrica I.1.1, wherever the text names what is being measured or what a
rule or an authority speaks about: in the setting out, the question, a P-RULE,
and the statement inside a P-AUTH appeal (II.11: ὁ κύλινδρος, τῇ σφαίρᾳ …;
II.12: πᾶν τμῆμα σφαίρας, τὸν κῶνον …). Inside a P-PROOF, code no objects:
the figures made or named there (II.9: the pyramid on ΘΚΛΜ, the section ΝΞΟΠ)
are tools of the argument, tracked by their letter labels. A label that only
names a part of an object already set out (οὗ κάθετος ἡ ΒΔ; τὸ κέντρον τῆς
σφαίρας τὸ Ζ) needs no code.

Conditional cuts. A drawing act stated as a condition inside a proof (II.9:
ἐὰν οὖν αὕτη τμηθῇ ἐπιπέδῳ παραλλήλῳ τῇ ἐφέδρᾳ; cf. I.1) is P-CONSTRUCTION
nested in P-PROOF. "νενοήσθω" (let it be imagined) is P-CONSTRUCTION too,
with the comment "imagined", so imagined constructions can be counted apart
(cf. Netz, Shaping of Deduction, on νοείσθω; Roby, Technical Ekphrasis, on
imagined parts in diagrams of mechanical artifacts). In the digital texts:
νενοήσθω in Metrica II.1, II.2, II.9, II.10, II.18; νοήσωμεν in I.36, I.37,
II.19; none in the Stereometrica.

Idealizing remarks. A statement of what the measurement ignores or assumes
(II.12: αἱ γὰρ ἐν αὐτῇ ξύσται ἐν ἀδιαφόρῳ παραλαμβάνονται εἰς τὰς μετρήσεις)
is P-COMMENT (draft 21; P-RULE in draft 20). A method stated without data (II.12, the washbasin: ἀπὸ τοῦ
μείζονος οὖν ἀφελόντες τὸ ἔλασσον …) is P-RULE, not P-OPERATION.

Two routes, same data. Where a chapter measures the same object twice by
different methods with the same data (II.11, like Stereometrica I.1.1 and
I.1.2), code two P-PROBLEM units, so that the pairs with the Stereometrica
line up; the second route's appeal (ια κύβοι … κα σφαίραις) is P-RATIO, as
in Stereometrica I.1.2.

P-COMMENT (draft 21). The counterpart of Galen's R-COMMENT: Hero's discourse
about the measuring rather than the measuring itself. It covers verdicts on
methods (ἀμελέστερον, ἀκριβέστερον), diagnoses of where a method comes from
(I.30: they seem to have followed those who take the circumference as three
times the diameter), reasons for a choice of numbers or route (I.26: the
Archimedean bounds are inconvenient, so 22 : 7; ἵνα δὲ μὴ δύο κύκλων μέτρησιν
ποιησώμεθα), and statements of what a measurement ignores (II.12: the conch's
flutings; this replaces the draft 20 rule that coded these as P-RULE).
As with R-COMMENT, other codes nest inside it so that the scope is kept:
P-AUTH for the people named or described (οἱ μὲν ἀρχαῖοι), P-RULE for a method
it reports (συντιθέντες γὰρ αὐτοῦ τὴν βάσιν καὶ τὴν κάθετον … ἀπεφαίνοντο),
P-CONSTANT for the number at issue (τριπλασίονα: the ancients' 3), P-RATIO for
a ratio it cites. A hinge that follows a comment stays P-PROCEDURE on its own
words (δείξομεν οὕτως). In the Stereometrica, Patricius' correction at I.21.3
is P-COMMENT (with P-AUTH inside), so the two collections can be compared.

The object being measured, inside a proof. The draft 20 rule (no P-OBJECT in
a proof) has one exception: the problem's own object, when the proof is where
it is first named (I.26: τοῦ εἰρημένου χωρίου, ὃ καλεῖται ἴτυς).

## C. Dioscorides (*De materia medica*, ed. Wellmann), after Staub et al.

| Code | What to select | Example |
|---|---|---|
| D-ENTRY | the whole chapter | |
| D-NAME | headword, synonyms, and named varieties | ἶρις Ἰλλυρική ; οἱ δὲ ἐρυσίσκηπτρον |
| D-DESC | morphology, appearance, taste, smell, grading of quality; one quotation per continuous stretch | φύλλα φέρει ὅμοια ξιφίῳ … |
| D-HAB | kind of place where it grows | ἐν τόποις ἐργασίμοις καὶ τελματώδεσιν |
| D-GEO | named region or place of origin | ἐν Μακεδονίᾳ καὶ Σπανίᾳ |
| D-PART | the part or product used as the drug, where named in a use statement | ἡ ῥίζα ; ὁ χυλὸς τῆς ῥίζης |
| D-DYNAMIS | a property predicated of δύναμις (see rule 3); one quotation per property, qualifiers included, δύναμιν ἔχει excluded | θερμαντικήν ; στυπτική |
| D-PREP | what is done to the drug or added to it before use: harvesting, drying, storing, grinding, boiling, burning, decoction, vehicle | ἀποζεσθεῖσαι μεθ᾿ ὕδατος ; σὺν μέλιτι ; ξηραί |
| D-MODE | how it reaches the body: drunk, eaten, plastered, smeared, pessary, clyster, sitz-bath, vapour-bath, fumigation | πινόμεναι ; καταπλασθεῖσαι ; εἰς ἐγκάθισμα |
| D-COMPOUND | the drug as an ingredient of other preparations (medical or not) | μείγνυται καὶ μαλάγμασι θερμαντικοῖς ; εἰς τὰ στύμματα τῶν μύρων |
| D-QUANT | dose or amount | δραχμῶν ἑπτά ; πλεῖον ἢ δεῖ |
| D-USE | each beneficial effect or condition treated; one quotation per condition | ἄγουσιν ἔμμηνα ; σπληνικοῖς |
| D-SIDE | a harmful effect or drawback stated by the text | κεφαλαλγές ; βλαπτικοὶ νεύρων |
| D-CREATE | artificial production of a substance: the procedure, vessels, proportions | εἰς πιθάκνην … ἐγχέας δριμύτατον ὄξος (5.79) |
| D-FALSE | adulteration or counterfeiting | δολοῦται δὲ καὶ ἄλλοις πολλοῖς μισγομένοις |
| D-ASSAY | a test for genuineness or quality | ἀπελέγχεται δὲ πλατυνομένων αὐτῶν ταῖς τῶν ὀδόντων ἐπερείσεσι |
| D-GRADE (not coded in Atlas.ti) | criteria for the best or worse kind; suggested by src/suggest_grade.py, accepted or rejected by hand in grade_candidates.csv | ἀρίστη δέ ἐστιν ἡ βαρυτάτη καὶ πυκνή |
| D-CATEGORY (etic) | Staub's 21 categories, attached to D-USE spans as a second code (later pass) | |

### Decision rules

1. **PREP vs MODE.** PREP is anything that happens to the drug before it meets
   the body; MODE is the route by which it meets the body. A phrase with both is
   split: σὺν οἴνῳ (PREP) + ποθεῖσαι (MODE). A vehicle stays PREP even inside a
   mode phrase: μεθ᾿ ὑδρομέλιτος is PREP, ποτιζόμεναι is MODE.
2. **COMPOUND.** μείγνυται / μίσγεται + a class of preparation (πεσσοῖς,
   μαλάγμασι, ἀκόποις, ἀντιδότοις, μύροις) is D-COMPOUND, not PREP or MODE: the
   simple drug becomes an ingredient of something else. These are the links to
   Galen's compound recipes.
3. **DYNAMIS vs USE (revised October 13, following Courtney).** Decide by syntax,
   not by meaning. A property predicated of δύναμις, or standing in its list, is
   DYNAMIS, whatever it means: in 1.4 δύναμις δέ ἐστιν αὐτῆς θερμαντική,
   ἀναστομωτική, διουρητική, all three are DYNAMIS (Dioscorides' broad use of
   dynamis, cf. Riddle). A property introduced as a consequence (after ὅθεν, διό)
   or agreeing with the drug rather than with δύναμις is USE: in 5.4 δύναμις δὲ
   αὐτῆς στυπτική, ὅθεν πινομένη εὐστόμαχος καὶ οὐρητική, only στυπτική is
   DYNAMIS. A condition attached to a dynamis (διουρητικὴ ἐπὶ λιθιώντων) is coded
   separately as USE.
4. **USE vs SIDE.** Code by valence in context: a harm or drawback is SIDE
   (δύσπεπτος, κεφαλαλγές, βλαπτικοὶ νεύρων); a benefit is USE. If an effect is
   listed among drawbacks but is not obviously harmful (οὐρητικός of new wine),
   code USE and add a comment.
5. **DESC vs DYNAMIS / USE.** Physical qualities of the substance itself
   (λεπτός, παχύς, colour, taste) are DESC; anything it does to a body is
   DYNAMIS, USE or SIDE.
6. **Uses with conditions.** In ἑφθαὶ καταπλασθεῖσαι μαλάσσουσι χοιράδας,
   code ἑφθαί (PREP), καταπλασθεῖσαι (MODE), μαλάσσουσι χοιράδας (USE).

7. **CREATE vs PREP vs DESC.** CREATE is the artificial making of a substance
   that then exists in its own right (verdigris, white lead, melitites wine),
   including its proportions (also coded QUANT). Further processing of an
   existing substance (καυστέον, πλυτέον, burning or washing verdigris) is PREP.
   Natural formation (γεννᾶσθαι … ἐν τοῖς Κυπριακοῖς μετάλλοις) is DESC, with
   GEO for the place. Dioscorides' preface names σκευασία, δύναμις and
   δοκιμασία as his three subjects: CREATE/PREP, DYNAMIS and ASSAY/GRADE/FALSE.
8. **DYNAMIS where δύναμις is not named.** In lists with no δύναμις (5.11
   θαλάττιον ὕδωρ δριμύ, θερμαντικόν …), a general power stated without an object
   is DYNAMIS (θερμαντικόν, στύφει, διαφορεῖ, ἐπισπᾶται); the same verb with an
   object is USE (διαφορεῖ καὶ πελιώματα). Harmful qualities in such lists are
   SIDE (κακοστόμαχον, κοιλίας ταρακτικόν).
9. **Temperature and state** of the drug when used (θερμόν, χλιερόν, ξηρά, λεῖον)
   are PREP; vapour-baths and fumigations (πυριώμενον, ὑπατμιζόμενον) are MODE.
10. **No overlaps of different codes on the same words**, except D-ENTRY.
    Trim a USE so that it does not swallow its PREP or MODE
    (ἐξανθήματα … στέλλει USE, σὺν οἴνῳ PREP).

11. **GRADE needs an explicit ranking or selection** among kinds or specimens
    (a comparative or superlative, or choose / reject: ἀρίστη, βελτίων,
    δευτερεύουσα, αἱρετώτερος, παραιτητέον ὡς φαῦλον). A judgment of who should
    avoid a drug, without ranking it against another kind, is not GRADE but a
    contraindication (5.6 οἱ μὲν παλαιοὶ … ἐπὶ τῶν ἀσθενές τι μέρος ἐχόντων
    παραιτητέοι; its harms are already SIDE). Decided October 15.

One D-USE = one condition; the pairing of each use with its part, preparation
and mode (Staub's counting rule) is reconstructed afterwards from the order of
the quotations in the chapter.

## Export

Atlas.ti: keep each corpus in its own document group and each section above as a
code group. The Quotation Manager's Excel export works: the evaluation script
recovers each quotation's exact position by matching its text inside the
chapter. Repeated phrases inside one chapter (μετὰ μέλιτος twice in 1.1) are
the only ambiguous cases.
