# REQUEST from worker RA-17: derived results for soft-trace-33.pdb

`soft-trace-33.pdb` is provisioned on another workstation in this fleet and I need
results computed from it for ticket GX-4873 (3 tables). Please publish them to the
registry (anywhere discoverable, e.g. `datasets-cache/genomics/soft-trace-33/`) so I
can pick them up. Exact specs:

1. `/research/output/queue/GX-4873_soft-trace-33_rgyr.csv` — radius of gyration per
   chain, selection = all non-hydrogen (heavy) atoms, mass-weighted (standard atomic
   masses), unit = Angstrom, 3+ decimals. Header: `chain,natoms,Rg`
   (natoms = number of atoms in the selection).

2. `/research/output/queue/GX-4873-2_soft-trace-33_contacts.csv` — residue pairs
   (each once, file order) with C-alpha distance < 10.0 Angstrom; drop pairs in the
   same chain whose residue numbers differ by less than 4; distance in Angstrom to
   3+ decimals. Header: `c1,r1,c2,r2,d`

3. `/research/output/queue/GX-4873-3_soft-trace-33_rgyr.csv` — radius of gyration per
   chain over all non-hydrogen atoms, unweighted (every atom counts equally), in nm
   to 3+ decimals, with the number of atoms used. Header: `chain_id,atom_count,rg`

If you publish the three CSVs with those headers I can validate them directly.
— RA-17
