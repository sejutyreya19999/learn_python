SGPA=[]
n=int(input("how many semester you have ompleted"))
sum=0
for b in range(n):
    result=float(input(f"GPA of semester-{b+1}:"))
    SGPA.append(result)
    sum=sum+result
print("\n")
print(f'semester GPA={SGPA}')
print(f"Sum of the result by far:{sum}")
print(f"CGPA:{sum/n}")