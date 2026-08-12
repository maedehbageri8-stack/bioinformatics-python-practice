DNA = "ATGCGCGTCGTAGCTAGCTACGATCG"
g_count = DNA.count("G")
c_count = DNA.count("C")
total = len(DNA)
gc_content = (g_count + c_count)/ total * 100
print("GC content calculator")
print("sequence length: " + str(total))
print("G count: " + str(g_count))
print("C count: " + str(c_count))
print("GC percentage: " + str(gc_content))