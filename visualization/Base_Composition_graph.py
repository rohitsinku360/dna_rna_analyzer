from tools_dna import fasta_validate, base_per, fetch_fasta
import matplotlib.pyplot as plt

data=fetch_fasta("AccessionNumber")
if fasta_validate(data) == True:
    seq = "".join(data.splitlines()[1:]).strip().upper()
    base_percentage = base_per(seq)
    bases = base_percentage.keys()
    values = base_percentage.values()
    bars=plt.bar(bases, values,color=["red","blue","green","orange"])
    plt.bar_label(bars, fmt="%.2f%%", padding=3)
    plt.title("Sample_Gene", fontsize=14)
    plt.xlabel("NITROGENOUS BASES", fontsize=14)
    plt.ylabel("PERCENTAGE (%)", fontsize=14)
    plt.tight_layout()
    plt.savefig("PngFilePath",dpi=300)
    plt.show()
else:
    print("Invalid input!")