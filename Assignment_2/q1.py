import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tensorflow.keras.datasets import mnist
#Load MNIST data 
# df = pd.read_csv("mnist.csv")

# Load the MNIST dataset
(X_train, y_train), (_, _) = mnist.load_data()


