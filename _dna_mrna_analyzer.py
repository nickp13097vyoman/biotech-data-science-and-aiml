# project 01: DNA & mRNA SEQUENCE ANALYZER
# BIOTECH CONCEPT: NUCLEOTIDE FREQUENCY, GC SKEW CALCULATION, AND DNA-TO-mRNA TRANSCRIPTION
# PYTHON CONCEPTS: UPPER(), .COUNT(), .REPLACE(), CONDITIONAL LOGIC, ROUND()

print("=== DNA & mRNA sequence analyzer ===")

dna_seq = input("enter a DNA coading sequence (e.g., ATGCGCTAGCTAGCTA): ").upper().strip()

if len(dna_seq) == 0:
  print("error: please enter a valid DNA sequence.")
else:
  g_count = dna_seq.count("G")
  c_count = dna_seq.count("C")

# calculate GC skew: (G - C) / (G + C)
if (g_count + c_count) > 0:
  gc_skew = (g_count - c_count) / (g_count + c_count)
else:
  gc_skew + 0.0

# transcribe DNA to mRNA
mrna_seq = dna_seq.replace("T", "U")

print("\n--- sequence analysis report ---")
print("DNA length:   ", len(dna_seq)< "bp")
print("GC skew:      ", round(gc_skew, 3))
print("mRNA sequence:", mrna_seq)
