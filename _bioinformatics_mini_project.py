# project 04: bioinformatics mini project - pairwise sequence similarity
# biotech concept: calculating hamming distance and persentage identityb between two DNA strands
# python concepts: zip(), sum(), conditional expressions, round()

print("=== DNA sequence similarity & identify calculator ===")

seq1 = input("enter first DNA sequence (e.g., ATGCGATAGC): ").upper().strip()
seq2 = input("enter second DNA sequence (e.g., ATGCGCTAGC): ").upper().strip()

if len(seq1) != len(seq2) or len(seq1) == 0:
  print("error: both DNA sequence must be non-empty and of equal length.")
else:
  # count matching and mismatching positions
  matches = sum(1 for a, b in zip(seq1, seq2) if a == b)
  mismatches = len(seq1) - matches
  similarity = (matches / len(seq1)) * 100

print("\n--- alignment summary ---")
print("sequence length:     ", len(seq1), "bp")
print("matching bases:      ", matches)
print("mismatches (distance):", mismatches)
print("sequence identity:    ", round(similarity, 2), "%")
