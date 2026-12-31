from tools_dna import fetch_protein, similarity_per
import matplotlib.pyplot as plt

#human hbb
human_seq, human_protein= fetch_protein("NM_000518.5", 51, 494)
print(len(human_seq))
print(len(human_protein))

#chimp hbb
chimp_seq,chimp_protein=fetch_protein("XM_508242.4", 171, 614)
human_chimp_Pr=similarity_per(human_protein,chimp_protein)
print("percent similarity of human and chimpanzee hbb: ",human_chimp_Pr)

#mouse hbb
mouse_seq,mouse_protein=fetch_protein("NM_001278161.1", 55, 498)
human_mouse_Pr=similarity_per(human_protein,mouse_protein)
print("percent similarity of human and mouse hbb: ",human_mouse_Pr)

#chicken hbb
chicken_seq,chicken_protein=fetch_protein("NM_205489.3", 81, 524)
human_chicken_Pr=similarity_per(human_protein,chicken_protein)
print("percent similarity of human and chicken hbb: ",human_chicken_Pr)

#zebrafish hbb
zebrafish_seq,zebrafish_protein=fetch_protein("NM_001003431.2", 146, 589)
human_zebrafish_Pr=similarity_per(human_protein,zebrafish_protein)
print("percent similarity of human and zebrafish hbb: ",human_zebrafish_Pr)

#identification of different base of human and chimpanzee
n0=0
position=0
for a,b in zip(human_seq,chimp_seq):
    if a==b:
        position+=1
        pass
    else:
        n0+=1
        position+=1
        print("different base at position: ",position)
        print("base of human: ",a,"and","base of chimpanzee: ",b)
print("count of different bases of human and chimpanzee: ",n0)

#graph
sim_per=[]
sim_per.append(human_chimp_Pr)
sim_per.append(human_mouse_Pr)
sim_per.append(human_chicken_Pr)
sim_per.append(human_zebrafish_Pr)
print(sim_per)
species=["Chimpanzee","Mouse","Chicken","Zebrafish"]
bars=plt.bar(species,sim_per)
plt.bar_label(bars,fmt="%.2f%%",padding=3)
plt.title("HBB protein similarity with human",fontsize=14,fontweight="bold",color="blue")
plt.xlabel("Species",fontsize=14,fontweight="bold")
plt.ylabel("Percentage (%)",fontsize=14,fontweight="bold")
plt.tight_layout()
plt.savefig("HBB_similarity_ graph.png",dpi=300)
        
input("press Enter to return back")
