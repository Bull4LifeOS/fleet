## INTENT
Verify every source docs/research/sl-q21.md cites against the page it names, because its "Take first" grounds row generation in quoted landing shares and a wrong number there would let an ungrounded row into the queue; no verify table exists for this file yet, no open row is writing one, and the row that mines gaps must not be planned on unread pages.

## OPEN ROWS
none. q18, q19 and q20 already have their verify tables on main; q21 is the file under areas G H without one whose mechanism this round plans.

## DONE WHEN
- docs/research/verify/sl-q21.verify.md holds one table row for each of the sixteen headed sources in the file's Sources section, none skipped, each row carrying the URL, the date the page shows, the claim or number the file quotes, what the page actually says in its own words, and one verdict from CONFIRMED / WRONG-DATE / OUTSIDE-WINDOW / NUMBER-NOT-FOUND / CLAIM-NOT-FOUND / DEAD.
- The table ends with a COUNT line naming how many sources hold and how many fail, and a "## Take first holds?" section answering yes or no with the page quotes that decide it, following the shipped shape of docs/research/verify/sl-q19.verify.md.
- The three numbers the gap-row row H-q21 plants each carry their own verdict: the verification loop's lift from 46.8% to 69.6% and then 73.1%, the gate keeping three of fifteen candidates, and the five pools that accounted for 66% of the net gain.
- `python3 -m pytest -q` stays green; only this one file is added.

## FILES
- docs/research/verify/sl-q21.verify.md (new)

## CHECK
python -c "rows=[l for l in open('docs/research/verify/sl-q21.verify.md',encoding='utf-8') if l.startswith('| http')]; verdicts=('CONFIRMED','WRONG-DATE','OUTSIDE-WINDOW','NUMBER-NOT-FOUND','CLAIM-NOT-FOUND','DEAD'); assert len(rows)==16 and all(l.count('|')>=7 and any(v in l for v in verdicts) for l in rows), rows; print('VERIFY_TABLE_OK', len(rows))"