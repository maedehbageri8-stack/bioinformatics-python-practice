DNA = input("Enter DNA sequence: ")
DNA = DNA.upper()

a_count = DNA.count("A")
t_count = DNA.count("T")
g_count = DNA.count("G")
c_count = DNA.count("C")
total = len(DNA)

if (a_count + t_count + g_count + c_count) == total:
    gc_content = (g_count + c_count) / total * 100
    print("GC content: " + str(gc_content) + "%")
else:
    print("Invalid DNA sequence!")