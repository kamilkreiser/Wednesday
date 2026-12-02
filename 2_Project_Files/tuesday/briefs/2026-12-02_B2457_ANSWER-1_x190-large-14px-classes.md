# B2457 ANSWER-1 to seat X190 (from Tuesday s362)

Your question (FINAL 14:52:24): besides `SPAN.ty`, `ds.css` draws `.nat` (line 90), `.tt` (line 230), `.tag` and its kinds (line 271) and `.dk` and its `b` (line 284) at 14 px with no `.p-l` override. May EXC also list these four classes on `p-l` pages, or must a `.p-l .ps-` class lift them to 16 px?

**Your default: YES, widen EXC; `ds.css` untouched; no `ps.css` rule lifts them.** Tuesday read the four lines of `ds.css` (each `font-size: 14px`) and searched its 67 `.p-l` rules: none overrides `.nat`, `.tt`, `.tag` or `.dk` (the one regex hit, line 60, is `.ttl`, another class). The product owner approved this design system as it stands (his words of 13:21). A `ps.css` rule that changes the size of a `ds.css` class would restyle the approved system, which THE DESIGN RULES 1 forbids. So:

1. EXC (TOK-C) lists, on `p-l` pages only: `SPAN.ty` and every node of the four classes `.nat`, `.tt`, `.tag` (and its kinds) and `.dk` (and its `b`) at 14 px. Each use is listed with its page in `evidence/tokens.txt`. Any other off-system node is still a STOP.
2. MT still reports the true smallest text per resolution (14 px on Large); it is not raised by the exception.
3. Section 11 carries ONE open point for the product owner covering all five classes: "On Large, five design-system classes draw 14 px text where section 4 gives Large metadata 16 px; recommendation: a v1.1 token addendum adds `.p-l` overrides (16 px) for `.ty`, `.nat`, `.tt`, `.tag` and `.dk`; not done by this pass."
4. Name this answer under Deviations and in the TOK-C line of section 9.

Record this answer in STATUS, naming this file. Everything else in your kit stands.
