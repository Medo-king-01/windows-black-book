# Wiring the build to content/source/sections/

State: the split exists and passes the token audit (`python3 tools/typed/split_source.py`).
The build still reads `content/source/Windows_Black_Book.md`; nothing is wired yet.

Remaining steps, in order:

1. **Entry metadata in the split files.** Card ids (`p5-2004`) and `origin` strings come
   from original line numbers and ancestor headings, which the split moves around. Have
   `split_source.py` emit one metadata comment per entry, e.g.
   `<!-- entry: p5|17|1 lines=2004-2013 origin=... -->`, immediately above the entry
   heading. Comment lines are excluded from the token audit (they carry no book text).

2. **Convert from files.** Add `tools/builders/typed_from_files.py`: read
   `content/source/sections/*.md` in filename order, take the section id from the
   `<!-- typed-section: ... -->` header (strip the `NN-` prefix and the `-1`/`-2` part
   suffix), and call `convert_section.build_card(entry, section_title)` per entry, using
   the metadata comment for id/origin. Output `tools/typed/cards.json` with the same
   shape `convert_all.py` writes today, so `fill.py` and `typed_cards.py` stay unchanged.

3. **Static chapter map.** Commit the 42-entry chapter -> section table as
   `tools/typed/chapter-map.json`; `build_merged.py` reads it instead of
   `assignment.json` (assignment.json stays as the record of the original mapping).

4. **Drop the chapter payload.** Stop emitting `book.chapters`, `book.groups`, `book.stats`
   from `book.js`; keep `book.meta`, `book.decisions`, `book.typed`. Update
   `tools/builders/build_merged.py` validations (chapter/anchor/group checks go),
   `src/services/book-data.js` (`order`, `groupOf`, `total`), `src/app/main.js` (`linkify`
   chapter links) and the tests that assert 42 chapters.

5. **Prove, then delete.** Two builds must give the same md5; all tests green; then
   `git rm content/source/Windows_Black_Book.md` and note it in the merge message.

## Progress

- Split + token audit: done (`2843d3d`). 14 files, 11776 tokens both sides.
- Entry metadata comments: done. Every entry block carries
  `<!-- entry: chapter|section|entry origin: … › … › الأسطر A–B -->`, and the origin
  strings match `tools/typed/cards.json` on spot checks (p5-2004 exact).
  Comment lines are the only thing the audit drops.
- Open: the source has 415 entry blocks but the converter produces 418 cards (419 with
  the split timing card), so `typed_from_files.py` must reproduce whatever the converter
  does for those blocks rather than assuming one card per block. Compare card ids and
  fields against `tools/typed/cards.json` before switching the build over.

## Where the file-based converter stands (typed_from_files.py)

Built and compared against `tools/typed/cards.json`:
- same 418 card ids, same per-section counts, 0 token mismatches inside every card;
- field text identical for 417 of 418 cards (one card, p16-2674, parses its heading into
  the wrong place);
- origin strings differ only in the trailing line number for 59 cards (the old converter
  counts one trailing line more than the trimmed entry span).
Next: fix those two, then switch `tools/build.py` over, drop the chapter payload, and
delete the single file.
