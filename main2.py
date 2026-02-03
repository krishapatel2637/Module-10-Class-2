file1 = open("Codingal.txt",'r')
file2 = open("two.txt",'w')
content = file1.readlines()
for i in range(1,len(content)+1):
    if(i%2==0):
        pass
    else:
        file2.write(content[i-1])
file1.close()
file2.close()