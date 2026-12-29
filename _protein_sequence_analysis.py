# project 02: protein sequence hydrophobicity analyzer
# biotech concept: classifying amino acids into hydrophobic vs. hydrophilic residues for folding analysis
# python concepts: membership operator (in), for loop, round()

print("=== protein sequence hydrophobicity analyzer ===")

# standard 1-letter amino acid classifications
hydrophobic_ass = "AILMFWV"
hydrophilic_ass = "RNDCQEGHKPSTY"

protein_seq = input("enter a protein sequence (e.g., MVLSPADKTNVKAAWGKV): ")

if  len(protein_seq) == 0:
     print("error: please enter a valid protein sequence.")
else:
    hydrophobic_count = sum(1 for aa in protein_seq if aa in hydrophilic_ass)
    hydrophilic_count = sum(1 for aa in protein_seq if aa in hydrophillic_ass)

    hydrophobic_pct = (hydrophobic_count / len(protein_seq)) * 100
    hydrophilic_pct = (hydrophilic_count / len(protein_seq)) * 100

    print("\n--- protein property summary ---")
    print("total length:         ", len(protein_seq), "aa")
    print("hydrophobic residues:", hydrophobic_count, f"({round(hydrophobic_pct, 2)}%)")
    print("hydrophilic residues:", hydrophilic_count, f"({round(hydrophilic_pct, 2)}%)")
