from functools import reduce

text = """
hello everyone im sajin
a data science student at mcc
hello im a student 
hello there 
"""
def mapper(line):
    words = line.split()
    return [(word,1) for word in words]

mapped = []
for line in text.split("\n"):
    mapped.extend(mapper(line))

shuffle = {}
for key,value in mapped:
    if key not in shuffle:
        shuffle[key] = []
    shuffle[key].append(value)

def reduce(key,values):
    return(key,sum(values))
reduced = []
for key in shuffle:
    reduced.append(reduce(key,shuffle[key]))
print("word count output:")
for word,count in reduced:
    print(word, ":", count)
'''
word count output:
hello : 3
everyone : 1
im : 2
sajin : 1
a : 2
data : 1
science : 1
student : 2
at : 1
mcc : 1
there : 1
'''