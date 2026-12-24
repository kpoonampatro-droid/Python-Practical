# with open("chapter05/sample.txt","w") as f:
#     f.write("I am a student")
#     f.write("\nI am a coder")/

sentences=["I am a student","\n I am an artist","\n I am a fresher"]
# with open("chapter05/sample.txt","w") as f:
#     f.writelines(sentences)
#     print("\nI am shinchan",file=f)

with open("chapter05/sample.txt","r") as f:
    # content=f.read(7)
    # print(type(content))
    # content=f.readlines()
    # print(content)
    for line in f:
        print(line.strip())
   