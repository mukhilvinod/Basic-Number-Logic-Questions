# a=['apple','bat','cat']
# result={}
# for i in a:
#     result[i]=len(i)
# print(result)

# a=[10,5,3,4,3,5,6]
# for i in a:
#     if a.count(i)>1:
#         print(i)
#         break


# a=['apple','banana','apple','orange','banana','apple']
# result={}
# for i,j in enumerate(a):
#     if j not in result:
#         result[j]={'count':0,'indec':[]}
#     if a.count(j) not in result[j]:
#         result[j]['count']=a.count(j)
#         result[j]['indec'].append(i)
# print(result)

#
# a=['apple','banana','apple','orange','banana','apple']
# result={}
# for i,j in enumerate(a):
#     if j not in result:
#         result[j]={}
#     if a.count(j) not in result[j]:
#         result[j][a.count(j)]=[]
#     result[j][a.count(j)].append(i)
# print(result)


# a=["eat","tea","tan","ate","nat","bat"]
# result={}
# for i in a:
#     s="".join(sorted(i))
#     if s not in result:
#         result[s]=[]
#     result[s].append(i)
# print(list(result.values()))

#
# a={
#  "P":12,
#  "Q":8,
#  "R":15,
#  "S":10,
#  "T":20
# }
# b=None
# for i,j in a.items():
#     if b is not None and j>b:
#         print(i)
#         break
#     b=j
#

# list=[['alice','bob'],['charlie','bob'],['bob','diana']]
# result={}
# for i,j in list:
#     if j not in result:
#         result[j]=[]
#     result[j].append(i)
# print(result)


# a=[
#  [1,2,3],
#  [4,5,6],
#  [7,8,9]
# ]
#
# result=[]
# for i in range(len(a)):
#     sum=[]
#     for j in range(len(a)-1,-1,-1):
#         sum.append(a[j][i])
#     result.append(sum)
# print(result)




