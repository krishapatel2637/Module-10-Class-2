file = open("Codingal.txt",'r')
print(file.read(12))
file.seek(0)
print(file.readline())
print(file.readlines())
file.seek(0)
for i in file:
    print(i)
file.close()