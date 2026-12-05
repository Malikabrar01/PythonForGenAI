
#To write or append a txt file
"""
file=open("fileHandling.txt","a")
file.write("\nHello, World!")
file.close()
"""

#to read a txt file
"""
file=open("fileHandling.txt","r")
data=file.read()
print(data)
file.close()
"""

#it also be done using with statement, which automatically closes the file after the block of code is executed
"""
with open("fileHandling.txt","r") as file:
    for line in file:
        print(line.strip())  # Prints each line in the file, stripped of leading/trailing whitespace
"""


#output as list of lines
with open("fileHandling.txt","r") as file:
    lines=file.readlines()  #reads all lines of the file and returns a list of lines ,readline() will return only first line
    for line in lines:
        print(line.strip())  # Prints each line in the file, stripped of leading/trailing whitespace


with open("newFile.txt","w") as file:
    file.write("This is a new file created using Python.\n")