#list
#tuple
#set
#dictionary


#list=['apple','orange']
#output=['apple':5
#
# data=[10,20,30]
# data1=data
# data.append(40)
# print(data1)

#
# data=([10,20],10,[10,20,30])
# data[0].append(40)
# print(data)
#
# list=['apple','bat','cat']

# for i in list:
#     key=i
#     value=len(i)
#     print({i:len(i)})

#a:1,b:2 ---> 1:a,2:b
# list={'a':1,"b":2,"c":3}
# for i,j in list.items():
#     print(j,":",i)




##pending
###[['alice','bob'],['charlie','bob'],['bob','diana']]

##### alice , charlie -----> bob
##### bob-----------> diana

# list=[['alice','bob'],['charlie','bob'],['bob','diana']]
# dict={}
# for i,j in list:
#     if j not in dict:
#         dict[j]=[]
#     dict[j].append(i)
# print(dict)



#[2,2,3,4,4,4]
#outpur { 2:2,3:1,4:3 }
#
# list=[2,2,3,4,4,4]
# dict={}
# for i in list:
#     dict[i]=list.count(i)
# print(dict)


# a='banana'
# b={}
# for i,ch in enumerate(a):
#     if ch not in b:
#         b[ch]=[]
#     b[ch].append(i)
# for k,v in b.items():
#     print(k,len(v),v)



# a="data science is fun data science"
# b=a.split()
# k={}
# for i,j in enumerate(b):
#     if j not in k:
#         k[j]=[]
#     k[j].append(i)
# for l,m in k.items():
#     print(l,":",len(m))

# a='swiss'
# for i in a:
#     if a.count(i)==1:
#         print(i)
#         break

#
# a=["red","blue","red","green"]
# b={}
# for i,j in enumerate(a):
#     if j not in b:
#         b[j]=[]
#     b[j].append(i)
# print(b)

#
# a=[10,5,3,4,3,5,6]
# for i in a:
#     if a.count(i)>1:
#         print(i)
#         break


# a=[1,2,3,2,4,1,5]
# b={}
# for i in a:
#     if a.count(i)>1:
#         b[i]=a.count(i)
# print(b)


# a=["cat","dog","lion","tiger","ant"]
# d={}
# for i in a:
#     l=len(i)
#     if l not in d:
#         d[l]=[]
#     d[l].append(i)
# print(d)


# a=["apple","bat","cat"]
# d={}
# for i in a:
#     d[i]=len(i)
# print(d)

#
# a={
#  "a":1,
#  "b":2,
#  "c":3
# }
# for i,j in a.items():
#     print(j,":",i)


# b={
#  "Alice":78,
#  "Bob":85,
#  "Charlie":92
# }
# maxx=max(b.values())
# for i,j in b.items():
#     if j==maxx:
#         print(i)

#
# A = [[1,2],
#      [3,4]]
# B = [[5,6],
#      [7,8]]
# result = [[0,0],
#           [0,0]]
# for i in range(len(A)):
#     for j in range(len(B[0])):
#         for k in range(len(B)):
#             result[i][j]+=A[i][k]*B[i][k]
# for r in result:
#     print(r)

#
# a=[
#  [1,2,3],
#  [4,5,6],
#  [7,8,9]
# ]
# result=[]
# for i in range(len(a[0])):
#     sum=0
#     for j in range(len(a)):
#         sum=sum+a[j][i]
#     result.append(sum)
# print(result)


# a=[
#  [1,2,3],
#  [4,5,6],
#  [7,8,9]
# ]
# r={}
# for i in range(len(a)):
#     sum=0
#     for j in range(len(a)):
#         sum+=a[i][j]
#     r[i]=sum
# print(r)


# a=["eat","tea","tan","ate","nat","bat"]
# d={}
# for i in a:
#     s="".join(sorted(i))
#     if s not in d:
#         d[s]=[]
#     d[s].append(i)
# for j,k in d.items():
#     print(j,":",k)


# a=[["Alice","Bob"],["Charlie","Bob"],["Bob","Diana"]]
# result={}
# for i,j in a:
#     if j not in result:
#         result[j]=[]
#     result[j].append(i)
# print(result)

#
# a=[
#  ["India","Kerala","Kochi"],
#  ["India","Tamil Nadu","Chennai"],
#  ["USA","California","LA"]
# ]
# result={}
# for i,j,k in a:
#     if i not in result:
#         result[i]={}
#     if j not in result[i]:
#         result[i][j]=[]
#     result[i][j].append(k)
# print(result)



#
# a=[[1,2],[1,3],[2,4]]
# result={}
# for i,j in a:
#     if i not in result:
#         result[i]=[]
#     result[i].append(j)
# print(result)


#
# a=[1,2,4,6]
# for i in range(1,a[-1]+1):
#     if i not in a:
#         print(i)


# a=[2,2,3,4,4,4]
# result={}
# for i in a:
#     if i not in result:
#         result[i]=a.count(i)
# print(result)



# a=["apple","banana","apple","orange","banana","apple"]
# result={}
# for i,j in enumerate(a):
#     if j not in result:
#         result[j]={}
#     if a.count(j) not in result[j]:
#         result[j][a.count(j)]=[]
#     result[j][a.count(j)].append(i)
# print(result)


# a=["apple","banana","apple","orange","banana","apple"]
# result={}
# for i,j in enumerate(a):
#     if j not in result:
#         result[j]={"count":0,'indice':[]}
#     if a.count(j) not in result[j]:
#         result[j]['count']+=1
#         result[j]['indice'].append(i)
# print(result)



#a doubt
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
# a=[ ["Electronics","Laptop",5],
#  ["Electronics","Phone",10],
#  ["Furniture","Chair",7] ]
# result={}
# for i,j,k in a:
#     if i not in result:
#         result[i]={}
#     if j not in result[i]:
#         result[i][j]=[]
#     result[i][j]=k
# print(result)


# a=[1,2,3,4]
# b=[3,4,5,6]
# c=[]
# for i in a:
#     if i in b:
#         c.append(i)
# print(c)

#
# a=[1,2,2,3,1,4]
# b=set(a)
# print(list(b))


#
# a=[1,2,3,4,5,6]
# result={'even':[],'odd':[]}
# for i in a:
#     if i%2==0:
#         result['even'].append(i)
#     else:
#         result['odd'].append(i)
# print(result)

# dict1 = {"a": 10, "b": 20}
# dict2 = {"b": 5, "c": 15}
# dict3={}
# for i,j in dict1.items():
#
#     dict3[i] = j
#     for k,m in dict2.items():
#         if i==k:
#             dict3[i]=j+m
#         else:
#             dict3[k]=m
# print(dict3)

# nums = [2,7,11,15]
# target = 9
# result=[]
# for i in nums:
#     for j in nums:
#         if i!=j and i+j==target:
#             result=[i,j]
#             break
#     if result:
#         break
# print(result)



# a=[
#  [1,2,3],
#  [4,5,6],
#  [7,8,9]
# ]
# b=[]
# for i in range(len(a)):
#  sum=[]
#  for j in range(len(a)-1,-1,-1):
#   sum.append(a[j][i])
#  b.append(sum)
# print(b)

#
# nums = [1,2,3,4,5]
# k = 2
# nums2=nums[-k:]
# nums3=nums[:len(nums)-k]
# result=nums2+nums3
# print(result)

# a=[1,2,3,2,1]
# b=a[::-1]
# if a==b:
#  print('True')
# else:
#  print("Not")
#
# a="apple"
# b="peach"
# result=[]
# for i in a:
#  if i in b and i not in result:
#   result.append(i)
# print(result[1:])

#
# a=["apple","ant","banana","bat","cat"]
# result={}
# for i in a:
#  if i[0] not in result:
#   result[i[0]]=[]
#  result[i[0]].append(i)
# print(result)

#
# a=[
#  [1,2,3],
#  [4,5,6]
# ]
# result=[]
# for i in range(len(a[0])):
#  mat=[]
#  for j in range(len(a)):
#   mat.append(a[j][i])
#  result.append(mat)
# print(result)


#
# data = {"A":5,"B":15,"C":8}
# t = 10
# r={}
# for i,j in data.items():
#  if j>t:
#   r[i]=j
# print(r)


# a=["apple","banana","cat"]
# result=''
# for i in a:
#  if len(i)>len(result):
#   result=i
# print(result)

#
# a="programming"
# b=[]
# for i in a:
#     if i not in b:
#         b.append(i)
# print(b)


# nums = [1,2,3,4,5]
# target = 6
# result=[]
#
# for i in nums:
#     for j in nums:
#         if i+j==target and i<j:
#             result.append((i,j))
# print(result)