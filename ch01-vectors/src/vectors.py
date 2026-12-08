# Import
import math

"""
Chapter 1: Vectors
    Vector addition and scalar multiplication
"""
# Vector addition 
def add(u: list[float], v: list[float]) -> list[float]:
    """
    Return the element-wise sum of two vectors of the same length, i.e. they live in the same space.

    Parameters:
    -----------
    u: list[float]
        A list of items, first vector.
    v: list[float]
        A list of items, second vector.

    Returns
    -------
    list[float]
        Addition of the two vectors, u + v.

    Raises
    ------
    ValueError
        Raised when  the two vectors, u and v, have different lengths.
    """
    # Validate length
    if len(v) != len(u):
        raise ValueError(f"Vectors must have the same length, got {len(v)} and {len(u)}")
    
    # Create an empty list
    result = []

    # Loop
    for i in range(len(v)):
        result.append(u[i] + v[i])

    # Return 
    return result

# Vector-scalar multiplication
def scale(c: float, v: list[float]) -> list[float]:
    """
    Return a vector, v multiplied by a scalar, c i.e. cv.

    Parameters
    ----------
    c: float
        A real number
    v: list[float]
        A vector
    
    Returns
    -------
    list[float]
        A scaled vector with a factor of c.
    """
    result = []
    for i in range(len(v)):
        v_i = c * v[i]
        result.append(v_i)
    return result

"""
Vectors: Chapter 2
    Dot product
"""
def dot(a: list[float], b: list[float]) -> float:
    """
    The dot product of two vectors, a and b.

    Parameters
    ----------
    a: list[float]
        The vector, a
    b: list[float]
        The vector, b

    Returns
    -------
    float
        The computed dot product.

    Raises
    ------ 
    ValueError: When len(a) != len(b)
    """
    if len(a) != len(b):
        raise ValueError(f"a and b have unequal lengths. i.e. a has {len(a)} and b has {len(b)}")

    result = []
    for i in range(len(a)):
        result.append(a[i] * b[i])

    total = 0
    for i in range(len(a)):
        total += result[i]
    return total

"""
Chapter 1: Vectors
Norm
"""
def norm(v: list[float]) -> float:
    """
    The square root of the dot product of vector, v against itself.

    Parameters
    ----------
    v: list[float]
        The vector to compute the norm.
    
    Returns
    -------
    float
        The norm of a vector, v.
    """
    return math.sqrt(dot(v, v))

"""
Chapter 1: Vectors
Distance
"""
def distance(a: list[float], b: list[float]) -> float:
    """
    How far apart vectors a and b are.

    Parameters
    ---------
    a: list[float]
        Vector a.
    b: list[float]
        Vector b.

    Returns
    -------
    float
        The distance between b and a, that is ||b - a||.
    """
    return norm(add(b, scale(-1, a)))

"""
Chapter 1: Vectors
cosine similarity
"""
def cosine_similarity(a: list[float], b: list[float]) -> float:
    """
    Cosine similarity, that is dot(a, b)/norm(a) * norm(b). 

    Parameters
    ----------
    a: list[float]
        Vector a
    b: list[float]
        Vectpr b
    
    Returns
    -------
    float
        How similar vector a and b are.
    """
    if not norm(a) or not norm(b):
        raise ValueError("norm = 0, indeterminate state!")
    return dot(a, b)/ (norm(a) * norm(b))
