def base_per(dna):
    percentage={}
    A_count=dna.upper().count("A")
    T_count=dna.upper().count("T")
    G_count=dna.upper().count("G")
    C_count=dna.upper().count("C")
    N_count=dna.upper().count("N")
    A_per=round((A_count/len(dna))*100,2)
    T_per=round((T_count/len(dna))*100,2)
    G_per=round((G_count/len(dna))*100,2)
    C_per=round((C_count/len(dna))*100,2)
    N_per=round((N_count/len(dna))*100,2)
    percentage.update({"A":A_per,"T":T_per,"G":G_per,"C":C_per,"N":N_per})
    return percentage