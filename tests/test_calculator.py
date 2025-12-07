import pytest

from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax

def test_simple_interest():
    correct_result1 = 10 * 100 * 300 / 100
    correct_result2 = 5 * 3 * 18 / 100
    zero_result = 0 * 0 * 0 / 100

    assert calculate_simple_interest(10, 100, 300) == correct_result1
    assert calculate_simple_interest(5, 3, 18) == pytest.approx(correct_result2)
    assert calculate_simple_interest(0, 0, 0) == zero_result

    with pytest.raises(ValueError, match='Values ​​cannot be negative'):
        calculate_simple_interest(-5, 5, -100)

def test_compound_interest():
    correct_result1 = 100 * (1 + 10/(100*1))**(1*20)
    correct_result2 = 7 * (1 + 2/(100*3))**(3*3)
    zero_result = 0 * (1 + 0/(100*1))**(1*0)

    assert calculate_compound_interest(100, 10, 20) == correct_result1
    assert calculate_compound_interest(7, 2, 3, 3) == pytest.approx(correct_result2)
    assert calculate_compound_interest(0, 0, 0) == zero_result

    with pytest.raises(ValueError, match='"n" must be a positive integer'):
        calculate_compound_interest(1000, 20, 50, -0.5)

def test_tax():
    correct_result1 = 500 * 50 / 100
    correct_result2 = 13 * 2 / 100
    zero_result = 0 * 0 / 100

    assert calculate_tax(500, 50) == correct_result1
    assert calculate_tax(13, 2) == pytest.approx(correct_result2)
    assert calculate_tax(0, 0) == zero_result

    with pytest.raises(ValueError, match='"tax_rate" cannot be less than zero or greater than one hundred'):
        calculate_tax(100, -10)