from tools_dna import fasta_validate, dna_to_rna, codon, stop_codon, cds_translate, fetch_fasta
import matplotlib.pyplot as plt

#fetching fasta
human_hbb=fetch_fasta("NM_000518.5",51,494)   
mouse_hbb=fetch_fasta("NM_001278161.1",55,498)
chimpanzee_hbb=fetch_fasta("XM_508242.4",171,614)
zebrafish_hbb=fetch_fasta("NM_001003431.2",146,589)
chicken_hbb=fetch_fasta("NM_205489.3",81,524)

#fetching sequence
seq1= "".join(human_hbb.splitlines()[1:]).strip()
seq2= "".join(mouse_hbb.splitlines()[1:]).strip()
seq3= "".join(chimpanzee_hbb.splitlines()[1:]).strip()
seq4= "".join(zebrafish_hbb.splitlines()[1:]).strip()
seq5="".join(chicken_hbb.splitlines()[1:]).strip()

#identification of different
 '''base of human and chimpanzee
n0=0
position=0
for a,b in zip(seq1,seq3):
    if a==b:
        position+=1
        pass
    else:
        n0+=1
        position+=1
        print("different base at position: ",position)
        print("base of human: ",a,"and","base of chimpanzee: ",b)
print("count of different bases of human and chimpanzee: ",n0)'''

#translation
human_protein=cds_translate(codon(dna_to_rna(seq1)))
mouse_protein=cds_translate(codon(dna_to_rna(seq2)))
chimpanzee_protein=cds_translate(codon(dna_to_rna(seq3)))
zebrafish_protein=cds_translate(codon(dna_to_rna(seq4)))
chicken_protein=cds_translate(codon(dna_to_rna(seq5)))
    
#human vs mouse
n1=0
for a,b in zip(human_protein,mouse_protein):
    if a!=b:
        pass
    else:
        n1+=1
p1=(n1/len(human_protein)*100)
# print("percentage similarity of human and mouse hbb: ", round(p1, 2))

#human vs chimpanzee
n2=0
for a,b in zip(human_protein,chimpanzee_protein):
    if a!=b:
        pass
    else:
        n2+=1
p2=(n2/len(human_protein)*100)
# print("percentage similarity of human and chimpanzee hbb: ", round(p2, 2))

#human vs zebrafish
n3=0
for a,b in zip(human_protein,zebrafish_protein):
    if a!=b:
        pass
    else:
        n3+=1
p3=(n3/len(human_protein)*100)
# print("percentage similarity of human and zebrafish hbb: ", round(p3, 2))

#human vs chicken
n4=0
for a,b in zip(human_protein,chicken_protein):
    if a!=b:
        pass
    else:
        n4+=1
p4=(n4/len(human_protein)*100)
# print("percentage similarity of human and chicken hbb: ", round(p4, 2))

#graph
names={"chimpanzee":p2,"mouse":p1,"chicken":p4,"zebrafish":p3}
bars=plt.bar(names.keys(),names.values())
plt.bar_label(bars,fmt="%.2f%%",padding=3)
plt.title("HBB protein similarity with human",fontsize=14)
plt.xlabel("Species",fontsize=14)
plt.ylabel("Percentage (%)",fontsize=14)
plt.tight_layout()
plt.savefig("similarity_graph.png",dpi=300)