from tools_dna import fasta_validate, dna_to_rna, len_dna, count_base, base_per, gc_content, rev_comp, codon
try:
    dna ="FastaFilePath"
    with open(dna, "r") as f:
        data = f.read()
except FileNotFoundError:
    print("File not found!")
else:
    if fasta_validate(data) == True:
        seq = "".join(data.splitlines()[1:]).strip()
        header = data.splitlines()[0]
        print("Header:", header)
        print("Length:", len_dna(seq))
        print("Base count:", count_base(seq))
        print("Base percentage:", base_per(seq))
        print("GC content:", gc_content(seq))
        print("Reverse complement:", rev_comp(seq))
        print("RNA sequence:", dna_to_rna(seq))
        print("codon sequence is:",codon(seq))
    else:
        print("Invalid input!")