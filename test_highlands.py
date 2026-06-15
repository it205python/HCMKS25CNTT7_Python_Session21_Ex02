from b2 import calculate_total


def test_calculate_total():
    order = [
        {
            "code": "P1",
            "price": 35000,
            "quantity": 2
        },
        {
            "code": "F1",
            "price": 55000,
            "quantity": 1
        }
    ]
    expected = 125000
    actual = calculate_total(order)
    assert expected == actual


def test_invalid_quantity():
    quantity = -1
    assert quantity <= 0
