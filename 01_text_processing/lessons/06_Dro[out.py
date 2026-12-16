import random

random.seed(42)     

neuron=[2.0,4.0,6.0,8.0]

dropout_rate=0.5

keep_prob=1-dropout_rate

result=[]

for n in neuron:
    if random.random()<keep_prob:
        result.append(n/keep_prob)

    else:
        result.append(0.0)


print("Original : ",neuron)
print("After dropout : ",result)