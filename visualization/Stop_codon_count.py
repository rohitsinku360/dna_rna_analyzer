from tools_dna import fasta_validate, codon
import matplotlib.pyplot as plt
try:
    dna="FastaFilePath"
    with open(dna,"r") as f:
        data=f.read()
except FileNotFoundError:
    print("File not found!")
else:
    if fasta_validate(data)==True:
        seq="".join(data.splitlines()[1:]).strip().upper()
        codons=codon(seq)
        stop_count={"TAA":codons.count("TAA"),"TAG":codons.count("TAG"),"TGA":codons.count("TGA")}
        bars=plt.bar(stop_count.keys()
stop_count.values(),color=["red","green","orange"])
        plt.bar_label(bars, fmt="{:,.0f}",padding=3)
        plt.title("Stop Codons of sample gene", 
fontsize=14)
        plt.xlabel("STOP CODON",fontsize=14)
        plt.ylabel("COUNT", fontsize=14)
        plt.tight_layout()
        plt.savefig("PngFilePath", dpi=300)
        plt.show()
    else:
        print("Invalid input!")