# file_obj=open("chapter05/notes.txt","w")

# file_obj.write("Hoyaaaaaaaaaaaaaaaaaaa!!!!")
# file_obj.write("\n Welcome to Hawaii")
# file_obj.close()

# file_obj=open("chapter05/notes.txt","r")


# with open("chapter05/notes.txt","w") as f:
#     f.write("Hello")
# print(f.closed)

with open("chapter05/notes.txt","w") as f:
    print(f.name)
    print(f.mode)
    # f.close()
print(f.closed)