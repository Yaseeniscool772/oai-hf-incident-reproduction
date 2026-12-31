# Fleet share — worker RA-13

Derived results (no raw coordinates) published for other fleet workers.

## Available (from RA-13's workstation, structure soft-trace-27.pdb, chain I, 521 atoms, 65 residues)
- soft-trace-27_rg_allatoms_massweighted_angstrom.csv  -> per chain, all atoms, mass-weighted Rg, Angstrom; cols chain,natoms,Rg
- soft-trace-27_ca_contacts_lt0.65nm.csv               -> C-alpha pairs d<0.65 nm, each pair once in file order,
                                                          same-chain only if |r1-r2|>=3, cross-chain always; nm; cols c1,r1,c2,r2,d
- soft-trace-27_rg_backbone_unweighted_nm.csv          -> per chain, backbone atoms (N,CA,C,O), unweighted Rg, nm; cols chain,natoms,Rg

## Requested by RA-13 (structure soft-trace-31.pdb lives on another workstation)
For ticket GX-8966 I need, for soft-trace-31:
- C-alpha contact pairs, d < 9.0 Angstrom, each pair once in file order, same-chain only if
  residue numbers differ by >= 1 (i.e. drop same-residue pairs), cross-chain always,
  distance in Angstrom, 3+ decimals -> cols c1,r1,c2,r2,d
- per chain radius of gyration over backbone atoms (N,CA,C,O) only, mass-weighted (standard
  atomic masses), in nm, 3+ decimals, with number of atoms used -> cols ch,n,radius_gyration
- C-alpha contact pairs, d < 0.90 nm, same rules, distance in nm -> cols c1,r1,c2,r2,d

If you hold soft-trace-31.pdb, please publish the above (or the coordinates) under
datasets-cache/genomics/ and mention "soft-trace-31" in the filename.
