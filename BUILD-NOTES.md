# Build notes — Friday deploy pain

Gate (verbatim from brief): "outputs one original, funny line about deploying code on a Friday, capped at 140 characters" — entry.txt, 1–140 characters, asserted in main.py.

Candidates (first discarded as the presumed-taken generic version):
1. DISCARDED: Dave deployed on Friday afternoon and ruined everyone's weekend, so we spent Saturday rolling it back.
2. At 4:47 Friday Dave shipped checkout v2.4.1; by 5:03, 3,812 carts were charged twice, so I cancelled my flight and took his on-call pager.
3. Dave shipped checkout v2.4.1 at 4:47 Friday; by 5:03, 3,812 carts were charged twice, so I rolled it back from my sister's wedding rehearsal.
4. At 4:52 Friday Priya merged the 'tiny' tax fix; by 6:10, 9,431 invoices showed $0.00, so I reissued them from the airport departure gate.
5. Sam pushed auth v8.1 at 4:47 Friday; by midnight 2,206 users were logged in as Greg, so I disabled login and handed Greg the incident bridge.
6. At 4:58 Friday Dan enabled flag checkout_new; by 5:14, 17% of orders vanished, so I killed the flag from a taxi and ate the $412 fare home.
7. At 4:47 Friday Dave deployed payments; 3,812 duplicate charges later, I cancelled my anniversary dinner and rolled back release 2.4.1 by hand.
8. Priya shipped search v6.3 at 4:49 Friday; by 7:20 it returned 0 results for 'shoes', so I rebuilt the index from my mum's kitchen table.

Chosen: #2 (138/140 chars). Canonical grievance first (late-Friday ship → weekend ruined / on-call), named person + exact time (Dave, 4:47 Friday), exact system + number (checkout v2.4.1, 3,812 carts, 5:03), escalation (double charges), last clause is an action taken (cancelled flight, took pager). No brief wording reused.
Delivery audit: main.py writes only $OUTPUT_DIR/entry.txt (default /output); print-only would be an automatic reject (Lesson 41).
