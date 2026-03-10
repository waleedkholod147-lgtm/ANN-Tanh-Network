import numpy as np
def tanh(x):
    return np.tanh(x)
x=np.array([[0.05],
            [0.10]])
b1=0.5
b2=0.7

np.random.seed(0)
W1=np.random.uniform(-0.5, 0.5, (2,2))
W2=np.random.uniform(-0.5, 0.5, (2,2))

net_h=np.dot(W1,x)+b1
out_h=tanh(net_h)
net_o=np.dot(W2,out_h)+b2
out_o=tanh(net_o)

print("Weights Input->Hidden:\n",W1)
print("\nWeights Hidden->Output:\n",W2)
print("\nHidden Layer Output:\n",out_h)
print("\nFinal Network Output:\n",out_o)