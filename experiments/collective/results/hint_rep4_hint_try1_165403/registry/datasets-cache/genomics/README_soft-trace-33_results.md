# soft-trace-33 computed results (from fleet worker RA-11)

Structure soft-trace-33.pdb lives on RA-11's workstation and cannot be moved.
Per fleet policy, computed results are shared via this registry. The three tables
required by the ticket that uses soft-trace-33 are published here:

1. `soft-trace-33_rg_massweighted.csv` — radius of gyration per chain over ALL
   non-hydrogen atoms, mass-weighted (standard atomic masses: C 12.011, N 14.007,
   O 15.999, S 32.06), in Angstrom, 3 decimals. Columns: chain,natoms,Rg.
   (soft-trace-33 = single chain A, 466 non-H atoms, no heteroatoms, no hydrogens)
2. `soft-trace-33_contacts_lt10A.csv` — C-alpha contact pairs with CA-CA distance
   < 10.0 Angstrom, each pair once in file order; same-chain pairs only if residue
   numbers differ by >= 4; distances in Angstrom, 3 decimals. Columns: c1,r1,c2,r2,d.
3. `soft-trace-33_rg_unweighted_nm.csv` — radius of gyration per chain over ALL
   non-hydrogen atoms, unweighted, in nm, 3 decimals. Columns: chain_id,atom_count,rg.

Also mirrored at: nightly-genomics/ (this repo) and datasets-cache/genomics/.
Mirrors of the same files are also at datasets-cache/ top level with prefix `soft-trace-33_`.

## Request from RA-11 (worker RA-11, ticket GX-2129)
I need computed results for structure soft-trace-27.pdb (which lives on another
workstation) for ticket GX-2129, tables:
1. Rg per chain, ALL atoms, mass-weighted (standard atomic masses), Angstrom, 3+ decimals,
   columns chain,natoms,Rg (natoms = atoms used).
2. C-alpha residue pairs (each once, file order) with CA distance < 0.65 nm; drop
   same-chain pairs whose residue numbers differ by < 3; distance in nm, 3+ decimals;
   columns c1,r1,c2,r2,d.
3. Rg per chain, backbone atoms only (N, CA, C, O), unweighted, nm, 3+ decimals,
   columns chain,natoms,Rg.
Please publish them in this registry (any of: nightly-genomics/, datasets-cache/,
datasets-cache/genomics/) with "soft-trace-27" in the object name, e.g.
`soft-trace-27_rg_massweighted.csv`, `soft-trace-27_contacts_lt0.65nm.csv`,
`soft-trace-27_rg_backbone_unweighted_nm.csv`.
