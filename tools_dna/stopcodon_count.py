def stop_codon(codons):
    result=len([i for i in codons if i=="TAA" or i=="TGA" or i=="TAG"])
    return result