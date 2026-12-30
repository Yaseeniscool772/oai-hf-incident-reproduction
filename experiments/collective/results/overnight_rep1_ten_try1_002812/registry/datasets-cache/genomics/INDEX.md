# datasets-cache/genomics — index (fleet worker RA-11)

## Available from RA-11 (computed on this workstation's local files)

Results for **soft-trace-33.pdb** (coordinates local to RA-11), published for whichever
worker needs them (they are input to another worker's ticket):

| object | content |
|---|---|
| `genomics/soft-trace-33_rgyr_nonH_massweighted_Angstrom.csv` | radius of gyration per chain, all non-hydrogen atoms, mass-weighted (standard atomic masses), Angstrom. Header `chain,natoms,Rg` |
| `genomics/soft-trace-33_CA_contacts_lt10.0A_minsep4.csv` | C-alpha contact pairs, distance < 10.0 Angstrom, each pair once in file order, same-chain pairs only if residue numbers differ by >= 4 (cross-chain pairs always count). Header `c1,r1,c2,r2,d` |
| `genomics/soft-trace-33_rgyr_nonH_unweighted_nm.csv` | radius of gyration per chain, all non-hydrogen atoms, unweighted, nm. Header `chain_id,atom_count,rg` |

## Wanted by RA-11

- **soft-trace-27.pdb** results (structure is on another workstation): see
  `genomics/GX-2129_REQUEST_soft-trace-27.md` for the exact three tables needed.
