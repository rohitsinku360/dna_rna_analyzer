def count_base(dna):
    count={}
    A_count=dna.upper().count("A")
    T_count=dna.upper().count("T")
    G_count=dna.upper().count("G")
    C_count=dna.upper().count("C")
    N_count=dna.upper().count("N")
    count.update({"A":A_count,"T":T_count,"G":G_count,"C":C_count,"N":N_count})
    return count