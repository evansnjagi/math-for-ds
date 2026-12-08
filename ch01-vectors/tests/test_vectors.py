"""
Chapter 1: Vector addition and scalar multiplication
    Tests
"""
# Import 
import pytest

from vectors import add, scale, dot, norm, distance, cosine_similarity

# 1. Vector addition test
def test_add_basic():
    # Vectors definition
    v = [1, 2]
    u = [3, -1]

    # Expected output
    expected = [4, 1]
    
    # Testing
    assert add(u, v) == expected


# 2. Test add for vectors with mismatch lenghts
def test_add_length_mismatch():
    # Vectors
    u = [1, 2, 3]
    v = [4, 5]

    # The test
    with pytest.raises(ValueError, match="same length"):
        add(u, v)

# 3. Test vector-scalar multiplication
def test_scale_basic():
   assert scale(2, [1, -3]) == [2, -6]

# 4. Test for floating point numbers
def test_scale_float():
    assert scale(0.1, [3]) == pytest.approx([0.3])

# 5. Test that scale does not modify the input
def test_scale_does_not_modify_input():
    # Arrange
    original = [1, 2, 3]
    v = [1, 2, 3]

    # Act
    result = scale(2, v)

    # Assert
    assert v == original
    assert result == [2, 4, 6]

"""
Vectors: Chapter 1
    The dot product
"""
def test_dot_return():
    expected = 12

    a = [1, 2, 3]
    b = [4, -5, 6]

    result = dot(a, b)
    assert result == expected 

def test_dot_raises_error():
    a = (1, 2, 3)
    b = (4, 5)

    with pytest.raises(ValueError, match = "unequal lengths"):
        dot(a, b)

def test_dot_does_not_modify_input():
    a = [1, 2, 3]
    b = [4, 5, 6]

    result = dot(a, b)

    assert result == 32
    assert a == a and b == b

def test_dot_empty_vectors():
    assert dot([],[]) == 0

"""
Vectors: Chapter 1
    Norm
"""
def test_norm_basic():
    expected = 5.0

    result = norm([3, 4])

    assert result == expected

def test_norm_empty_list():
    expected = 0

    result = norm([])
    assert result == expected

def test_norm_single_entry():
    expected = 7

    result = norm([7])

    assert result == expected

def test_norm_does_not_modify_input():
    original = [3, 4]

    norm(original)

    assert original == [3, 4]

"""
Chapter 1: Vectors
Distance
"""
def test_distance_basic():
    a = [1, 2]
    b = [2, 4]

    expected = 2.236067977 # rtol is e-8.

    result = distance(a, b)

    assert result == pytest.approx(expected)

def test_distance_same_vector():
    a = [1, 2]

    expected = 0.0

    result = distance(a, a)

    assert result == expected 


def test_distance_always_positive_equal_zero():
    a = [-1, -2]

    b = [-4, -6]

    result = distance(a, b)

    assert result >= 0

def test_distance_associative():
    a = [1, 2]
    b = [4, 6]

    result = distance(a, b)
    result_reversed = distance(b, a)

    assert result == result_reversed

def test_distance_does_not_modify_input():
    a = [1, 2]
    b = [4, 6]

    distance(a, b)

    assert a == [1, 2] and b == [4, 6]

"""
Chapter 1: Vectors
Cosine similarity
"""
def test_cosine_similarity_basic():
    a = [3, 4]
    b = [2, 0]

    result = cosine_similarity(a, b)

    assert result == pytest.approx(0.6)

def test_cosine_similarity_follows_cauchy_schwarz_inequality():
    a  = [1, 1]
    b = [2, 2]

    assert abs(cosine_similarity(a, b)) <= 1

def test_cosine_similarity_parallel_vectors():
    a  = (1, 2)
    b = (2, 4)
    c = (-1, -2)

    result = cosine_similarity(a, b)
    result_opposite = cosine_similarity(a, c)

    assert abs(result) == pytest.approx(1) and abs(result_opposite) == pytest.approx(1)

def test_cosine_similarity_does_not_change_input():
    a = [1, 2]
    b = [2, 4]

    result = cosine_similarity(a, b)

    assert a == [1, 2] and b == [2, 4]

def test_cosine_similarity_zero_norm():
    a = [1, 1]
    b = [0, 0]

    with pytest.raises(ValueError, match="indeterminate state"):
        cosine_similarity(a, b)    
