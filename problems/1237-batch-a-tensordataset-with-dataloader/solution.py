import torch
from torch.utils.data import TensorDataset, DataLoader

def batch_stats(X, y):
    """Wrap X and y in TensorDataset + DataLoader(batch_size=4, shuffle=False).

    Return (num_batches, first_batch_X_shape_tuple).
    """
    dataset = TensorDataset(X, y)
    batches = DataLoader(dataset, batch_size = 4, shuffle = False)

    num_batchs = 0
    first_batch_X_shape_tuple = None

    for X_batch, y_batch in batches:
        if first_batch_X_shape_tuple == None:
            first_batch_X_shape_tuple = tuple(X_batch.shape)
        num_batchs += 1

    return num_batchs, first_batch_X_shape_tuple
