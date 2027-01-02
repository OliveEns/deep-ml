import torch

def grad_of_quadratic(x_value: float) -> float:
    
    x = torch.tensor(x_value, dtype = torch.float32, requires_grad = True)

    z = x ** 2 + 3 * x + 2

    z.backward()

    return x.grad.item()
