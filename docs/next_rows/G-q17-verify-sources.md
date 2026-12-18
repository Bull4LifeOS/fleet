## INTENT
Verify every source docs/research/sl-q17.md cites against the page it names, because its "Take first" retirement pass is built on fourteen quoted measurements and a wrong number there would move kit prose the wrong way; no verify table exists for this file yet, no open row is writing one, and the row that retires rule prose must not be planned on unread pages.

## OPEN ROWS
none. sl-q18, q19 and q20 already have their verify tables on main; q17 is the only file under areas G H without one.

## DONE WHEN
- docs/research/verify/sl-q17.verify.md holds one table row for each of the fourteen headed sources in the file's Sources section, none skipped, each row carrying the URL, the date the page shows, the claim or number the file quotes, what the page actually says in its own words, and one verdict from CONFIRMED / WRONG-DATE / OUTSIDE-WINDOW / NUMBER-NOT-FOUND / CLAIM-NOT-FOUND / DEAD.
- The table ends with a COUNT line naming how many sources hold and how many fail, and a "## Take first holds?" section answering yes or no with the page quotes that decide it, following the shipped shape of docs/research/verify/sl-q19.verify.md.
- The two numbers the retirement row G-q17 plants carry their own verdicts: violations 38.1% with the policy in the rules file against 1.7% presented immediately before execution, and the 278-word file's fall from 99.0 to 67.7 percent on hidden tests.
- `python3 -m pytest -q` stays green; only this one file is added.

## FILES
- docs/research/verify/sl-q17.verify.md (new)

## CHECK
python -c "rows=[l for l in open('docs/research/verify/sl-q17.verify.md',encoding='utf-8') if l.startswith('| http')]; verdicts=('CONFIRMED','WRONG-DATE','OUTSIDE-WINDOW','NUMBER-NOT-FOUND','CLAIM-NOT-FOUND','DEAD'); assert len(rows)==14 and all(l.count('|')>=7 and any(v in l for v in verdicts) for l in rows), rows; print('VERIFY_TABLE_OK', len(rows))"