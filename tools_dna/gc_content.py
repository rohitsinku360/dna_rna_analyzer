def gc_content(dna):
    per = "%"
    gc = dna.upper().count("G") + dna.upper().count("C")
    total = len(dna) - dna.upper().count("N")
    gc_per = round((gc / total) * 100, 2)
    return f"{gc_per} {per}"