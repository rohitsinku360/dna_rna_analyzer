import matplotlib.pyplot as plt

plt.figure(figsize=(10,3))
plt.xlim(0, 31)
plt.ylim(3.5,5.5)
seq1="ATGGTGCATCTGACTCCTGAGGAGAAGTCT"
seq2="ATGGTGCACCTGACTCCTGAGGAGAAGTCT"
position=0
for a,b in zip(seq1,seq2):
    position+=1
    if a!=b:
        color="red"
    else:
        color="black"
    plt.text(position,5,a,color=color,fontweight="bold",fontsize=14)
    plt.text(position,4,b,color=color,fontweight="bold",fontsize=14)
plt.text(1,5.25,"Human_hbb_1-30",fontweight="bold",fontsize=14)
plt.text(1,4.25,"chimpanzee_hbb_1-30",fontweight="bold",fontsize=14)
plt.title("human chimp hbb alignment",fontweight="bold",fontsize=20,color="blue")
plt.axis("off")
plt.show()