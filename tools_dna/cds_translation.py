from tools_dna.codon_table import codon_table
def cds_translate(codons):
    protein=[]
    for i in codons:
        amino=codon_table.get(i)
        if amino=="Stop":
            break
        elif amino=="X":
            protein.append(amino)
        else:
            protein.append(amino)
    return "".join(protein)