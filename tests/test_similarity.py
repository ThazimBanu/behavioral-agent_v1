import numpy as np
from agent.model import cosine_sim

def test_cosine_similarity_basic():
    a = np.array([[1.0, 0.0]])
    b = np.array([[1.0, 0.0]])
    c = np.array([[0.0, 1.0]])

    assert cosine_sim(a, b) == 1.0
    assert cosine_sim(a, c) < 0.1
