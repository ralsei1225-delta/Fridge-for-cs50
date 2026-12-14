import pytest
from entities import Fridge, Food, Socket


def test_put_to_fridge_success():
    test_food = Food("Shashlik", 5, 60)
    test_fridge = Fridge("Nvidia", "Freezer", 7, [])

    result = test_fridge.put_to_fridge(test_food)

    assert result == 1
    assert test_food in test_fridge.foods


def test_put_to_fridge_failure():
    test_food = Food("Shashlik", 5, 60)
    test_fridge = Fridge("Nvidia", "Freezer", 0, [])

    result = test_fridge.put_to_fridge(test_food)

    assert result == 0
    assert test_food not in test_fridge.foods


def test_freeze():
    test_food = Food("Shashlik", 5, 60)
    test_fridge = Fridge("Nvidia", "Freezer", 7, [])

    test_fridge.put_to_fridge(test_food)
    test_fridge.freeze()

    assert test_fridge.foods[0].temperature == 60

if __name__ == "__main__":
    raise SystemExit(pytest.main(["-v", __file__]))

test_put_to_fridge_success()
test_put_to_fridge_failure()
test_freeze()

