#GC content calculator
sequence= input ("Enter DNA Sequence:").upper()
g_count = sequence.count("G")
C_count = sequence.count("C")
gc_content =((g_count + C_count)/ len(sequence))*100
print("DNA Sequence:",sequence)
print("G Count     :",g_count)
print("C Count     :",C_count)
print("GC Content  :",round(gc_content,2), "%")