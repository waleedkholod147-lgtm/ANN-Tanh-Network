
This project demonstrates a basic forward pass of a small neural network implemented.

It includes:

Random weight initialization

Hyperbolic tangent (tanh) activation function

One hidden layer

One output layer

The code is designed for educational purposes to help understand how neural networks compute outputs.

📌 Features

✅ Pure NumPy implementation (no ML frameworks)

✅ Reproducible results using a random seed

✅ Clear step-by-step forward propagation

✅ Simple and easy to modify

🧮 Network Architecture
Input Layer (2 neurons)
        ↓
Hidden Layer (2 neurons, tanh activation)
        ↓
Output Layer (2 neurons, tanh activation)
⚙️ How It Works

Input Vector

x = [[0.05],
     [0.10]]

Weights Initialization

Random values between -0.5 and 0.5

Fixed seed for reproducibility

Bias Values

Hidden layer bias = 0.5

Output layer bias = 0.7

Forward Pass Steps

Compute hidden layer net input

net_h = W1 · x + b1

Apply activation function

out_h = tanh(net_h)

Compute output layer net input

net_o = W2 · out_h + b2

Final output

out_o = tanh(net_o)

Output

The program prints:

Input → Hidden weights

Hidden → Output weights

Hidden layer activations

Final network output

🎯 Learning Goals

This project helps you understand:

Matrix multiplication in neural networks

Activation functions

Weight initialization

Forward propagation mechanics

📄 License

This project is open-source and free to use for learning purposes
