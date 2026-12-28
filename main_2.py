from tools_dna import fasta_validate, dna_to_rna, len_dna, count_base, base_per, gc_content, rev_comp, codon, stop_codon
try:
    dna ="/storage/emulated/0/Dna_analyzer_tools/Human_Chromosome_1.txt"
    with open(dna, "r") as f:
        data = f.read()
except FileNotFoundError:
    print("File not found!")
else:
    if fasta_validate(data) == True:
        seq = "".join(data.splitlines()[1:]).strip()
        header = data.splitlines()[0]        
        clean_header = header.lstrip('>')
        parts =clean_header.split(maxsplit=1)
        accession = parts[0]
        description = parts[1]
        print("Accession:", accession)
        print("Description:", description)
        print("Length:", len_dna(seq))
        print("Base count:", count_base(seq))
        print("Base percentage:", base_per(seq))
        print("GC content:", gc_content(seq))
        print("Reverse complement:", rev_comp(seq))
        print("RNA sequence:", dna_to_rna(seq))
        codons=codon(seq)
        print("stop codon count: ",stop_codon(codons))
    else:
        print("Invalid input!")