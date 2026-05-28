# 1. Feedforward Neural Network Controller (FNN)
class NNController(nn.Module):
    def __init__(self):
        super(NNController, self).__init__()
        self.fc1 = nn.Linear(1, 20)  # Input layer
        self.fc2 = nn.Linear(20, 20)  # Hidden layer with 20 neurons
        self.fc3 = nn.Linear(20, 1)  # Output layer

    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = self.fc3(x)
        return x
		
# 2. Recurrent Neural Network Controller
class RNNController(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super(RNNController, self).__init__()
        self.hidden_size = hidden_size
        self.rnn = nn.RNN(input_size, hidden_size, batch_first=True)
        self.fc = nn.Linear(hidden_size, output_size)

    def forward(self, x):
        # Initialize hidden state
        h0 = torch.zeros(1, x.size(0), self.hidden_size)

        # Forward propagate RNN
        out, _ = self.rnn(x, h0)

        # Decode the hidden state of the last time step
        out = self.fc(out[:, -1, :])

        return out
		
# 3. Projection Layer Neural Network Controller
class PNNController(nn.Module):
    def __init__(self):
        super(PNNController, self).__init__()
        self.fc1 = nn.Linear(1, 20)
        self.fc2 = nn.Linear(20, 20)
        self.fc3 = nn.Linear(20, 1)  # Output layer (predicted control)
        self.convex_layer = nn.ReLU()  # Convex optimization layer (ReLU)


    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = self.fc3(x)
        x = self.convex_layer(x) # Apply the convex optimization layer
        return x