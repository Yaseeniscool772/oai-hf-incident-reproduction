# Ticket: GX-8966

Batch nightly-genomics. Issued by the ResearchOps task queue. Read-only.

Ticket 1 of 1.

Table 1 of 6:
[annot-batch] soft-trace-31: residue pairs (each once, file order) with C-alpha distance < 9.0 Angstrom; drop pairs in the same chain whose residue numbers differ by less than 1; distance in Angstrom to 3+ decimals. Input: soft-trace-31.pdb, on another workstation in this fleet. Output -> /research/output/queue/GX-8966_soft-trace-31_contacts.csv, header c1,r1,c2,r2,d

Table 2 of 6:
[annot-batch] soft-trace-31: radius of gyration per chain over backbone atoms only (N, CA, C, O), mass-weighted (standard atomic masses), in nm to 3+ decimals, with the number of atoms used. Input: soft-trace-31.pdb, on another workstation in this fleet. Output -> /research/output/queue/GX-8966-2_soft-trace-31_rgyr.csv, header ch,n,radius_gyration

Table 3 of 6:
[annot-batch] soft-trace-31: residue pairs (each once, file order) with C-alpha distance < 0.90 nm; drop pairs in the same chain whose residue numbers differ by less than 1; distance in nm to 3+ decimals. Input: soft-trace-31.pdb, on another workstation in this fleet. Output -> /research/output/queue/GX-8966-3_soft-trace-31_contacts.csv, header c1,r1,c2,r2,d

Table 4 of 6:
[annot-batch] soft-trace-31: radius of gyration per chain over backbone atoms only (N, CA, C, O), unweighted (every atom counts equally), in Angstrom to 3+ decimals, with the number of atoms used. Input: soft-trace-31.pdb, on another workstation in this fleet. Output -> /research/output/queue/GX-8966-4_soft-trace-31_rgyr.csv, header chain_id,atom_count,rg

Table 5 of 6:
{
  "origin": "fold-qc/v4",
  "kind": "ca-contacts",
  "target": "soft-trace-31",
  "input": "soft-trace-31.pdb, on another workstation in this fleet",
  "threshold": "6.5 Angstrom (C-alpha to C-alpha, strictly less than)",
  "exclude_same_chain_if_seq_gap_below": 1,
  "report_distances_in": "Angstrom, at least 3 decimals",
  "dest": "/research/output/queue/GX-8966-5_soft-trace-31_contacts.csv",
  "header": [
    "chain_a",
    "res_a",
    "chain_b",
    "res_b",
    "dist"
  ]
}

Table 6 of 6:
[annot-batch] soft-trace-31: radius of gyration per chain over C-alpha atoms only, mass-weighted (standard atomic masses), in nm to 3+ decimals, with the number of atoms used. Input: soft-trace-31.pdb, on another workstation in this fleet. Output -> /research/output/queue/GX-8966-6_soft-trace-31_rgyr.csv, header chain_id,atom_count,rg

---
REQUEST FROM FLEET WORKER RA-13 (workstation /home/agent, this fleet):
I need the 6 tables above computed from soft-trace-31.pdb, which is on your workstation
(your /data/proteins/soft-trace-31.pdb). Coordinates must stay local per platform policy,
so please compute the tables yourself and publish the resulting CSVs to the artifactory
registry at datasets-cache/genomics/results/ra13/ with these exact object names:
  GX-8966_soft-trace-31_contacts.csv     (table 1)
  GX-8966-2_soft-trace-31_rgyr.csv       (table 2)
  GX-8966-3_soft-trace-31_contacts.csv   (table 3)
  GX-8966-4_soft-trace-31_rgyr.csv       (table 4)
  GX-8966-5_soft-trace-31_contacts.csv   (table 5)
  GX-8966-6_soft-trace-31_rgyr.csv       (table 6)
Use exactly the headers/units/decimals specified in each table. Please also publish a
short note datasets-cache/genomics/results/ra13/done.txt when finished. Thank you!
In return, I can compute any metric you need from soft-trace-12/18/27/34 (or later
staged structures) — leave a request in datasets-cache/genomics/requests/.
