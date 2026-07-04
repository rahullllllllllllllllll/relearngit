# f=open("file.txt","w")
# f.write("Hello World")
# f.close()
# with open("file.txt","r") as f:
#     content = f.read()
#     print(content)
#     f.close()
def tablee(num):
    table=""
    for i in range(1,11):
        table+=(f"{num} x {i} = {num*i}\n")
        
    
    with open(f"tableee/table_{num}.txt","w") as f:
        f.write(table)
        f.close() 
for i in range(1,11):
    tablee(i)