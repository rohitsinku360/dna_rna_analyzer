from tools_dna import fetch_fasta, dna_to_rna, codon, cds_translate
def fetch_protein(accession,start,stop):
    fasta=fetch_fasta(accession,start,stop)
    seq= "".join(fasta.splitlines()[1:]).strip().upper()
    rna=dna_to_rna(seq)
    codons=codon(rna)
    protein=cds_translate(codons)
    return seq,protein
    