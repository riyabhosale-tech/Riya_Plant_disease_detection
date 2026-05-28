
#nums=[1,4,6,10,11,12,13,14,17,18]

#for i in range (len(nums)): 
    # print(i) # what is I value 
    #if i%2==0: # condition apply 
       # print(nums[i])  #by using indexing find out the numbers  
n=5
for i in range (n):
    print(i,"hi")
    for j in range(0,i):
        print(j,"hello")
        print("*",end="") 

   # print("")
# lst=[4,8,9,7]
# lst.insert(2,10)
# print(lst)

text = input("Enter a word: ")

# reverse the text
rev = text[::-1]

if text == rev:
    print("Palindrome")
else:
    print("Not Palindrome")