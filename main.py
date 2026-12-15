import os

TEXT = """THE SELF-BUILDING PIVOT TABLE (Google Sheets)
Paste in E2; one cell spills a sorted summary that grows as rows are added:
=LET(r,A2:A,s,C2:C,u,SORT(UNIQUE(FILTER(r,r<>""))),HSTACK(u,MAP(u,LAMBDA(x,SUMIF(r,x,s))),MAP(u,LAMBDA(x,COUNTIF(r,x))),MAP(u,LAMBDA(x,IFERROR(AVERAGEIF(r,x,s),0)))))
Example (A:C in, E:H out):
Region Rep Sales -> Region Total Orders Avg
North  Ana 120   -> East   50    1      50
South  Bo  80    -> North  150   2      75
North  Cy  30    -> South  100   2      50
East   Di  50
South  Ed  20
When: the month-end hour of rebuilding/refreshing a pivot, sorting and re-totalling by region (swap A/C for category/amount). Open ranges catch new rows alone.
Checklist:
- #REF! = spill blocked: clear E:H below/right of E2.
- Avg 0 / totals low? Text sales ("$120") are skipped: store as numbers.
- "North " vs "North" = two rows: trim trailing spaces in A.
- Blank-region rows vanish: SUM(C2:C) must equal SUM(F2:F).
- Ranges start row 2, else the header becomes a region."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
