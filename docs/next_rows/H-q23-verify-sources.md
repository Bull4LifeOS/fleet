## INTENT
Verify every source docs/research/sl-q23.md cites against the page it names, because its "Take first" is a cut rule whose safety rests on quoted false-kill and continuation numbers; no verify table exists for this file yet, no open row is writing one, and a detector that ends a working turn must not be planned on unread pages.

## OPEN ROWS
none. q18, q19 and q20 already have their verify tables on main; q23 is the file under areas G H without one whose mechanism this round plans.

## DONE WHEN
- docs/research/verify/sl-q23.verify.md holds one table row for each of the five headed sources in the file's Sources section, none skipped, each row carrying the URL, the date the page shows, the claim or number the file quotes, what the page actually says in its own words, and one verdict from CONFIRMED / WRONG-DATE / OUTSIDE-WINDOW / NUMBER-NOT-FOUND / CLAIM-NOT-FOUND / DEAD.
- The table ends with a COUNT line naming how many sources hold and how many fail, and a "## Take first holds?" section answering yes or no with the page quotes that decide it, following the shipped shape of docs/research/verify/sl-q19.verify.md.
- The two numbers the fingerprint row H-q23 plants each carry their own verdict: continuation beating both restart policies in 216 of 224 configurations, and the false-kill rates of 1.0% and 27.8% the calibrated threshold produced.
- `python3 -m pytest -q` stays green; only this one file is added.

## FILES
- docs/research/verify/sl-q23.verify.md (new)

## CHECK
python -c "rows=[l for l in open('docs/research/verify/sl-q23.verify.md',encoding='utf-8') if l.startswith('| http')]; verdicts=('CONFIRMED','WRONG-DATE','OUTSIDE-WINDOW','NUMBER-NOT-FOUND','CLAIM-NOT-FOUND','DEAD'); assert len(rows)==5 and all(l.count('|')>=7 and any(v in l for v in verdicts) for l in rows), rows; print('VERIFY_TABLE_OK', len(rows))"