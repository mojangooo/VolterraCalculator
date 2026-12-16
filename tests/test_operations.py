import copy

import numpy as np

from Volterra_Operations_noncausal import addVolterraSystems, subtractVolterraSystems, multiplyVolterraSystem

ORDERS = ['h0', 'h1', 'h2', 'h3', 'h4', 'h5']


def test_add_two_systems_is_elementwise_sum(small_system):
	a, b = small_system(seed=1), small_system(seed=2)
	result = addVolterraSystems(a, b)
	for h in ORDERS:
		np.testing.assert_allclose(getattr(result, h), getattr(a, h) + getattr(b, h))


def test_add_three_systems(small_system):
	a, b, c = small_system(seed=1), small_system(seed=2), small_system(seed=3)
	result = addVolterraSystems(a, b, c)
	for h in ORDERS:
		np.testing.assert_allclose(getattr(result, h), getattr(a, h) + getattr(b, h) + getattr(c, h))


def test_subtract_system_from_itself_is_zero(small_system):
	a = small_system(seed=1)
	result = subtractVolterraSystems(a, a)
	for h in ORDERS:
		np.testing.assert_array_equal(getattr(result, h), np.zeros_like(getattr(a, h)))


def test_subtract_is_elementwise_difference(small_system):
	a, b = small_system(seed=1), small_system(seed=2)
	result = subtractVolterraSystems(a, b)
	for h in ORDERS:
		np.testing.assert_allclose(getattr(result, h), getattr(a, h) - getattr(b, h))


def test_multiply_scales_every_kernel(small_system):
	a = small_system(seed=1)
	result = multiplyVolterraSystem(a, 2.5)
	for h in ORDERS:
		np.testing.assert_allclose(getattr(result, h), 2.5 * getattr(a, h))


def test_operations_do_not_modify_inputs(small_system):
	a, b = small_system(seed=1), small_system(seed=2)
	a_before, b_before = copy.deepcopy(a), copy.deepcopy(b)

	addVolterraSystems(a, b)
	subtractVolterraSystems(a, b)
	multiplyVolterraSystem(a, 3.0)

	for h in ORDERS:
		np.testing.assert_array_equal(getattr(a, h), getattr(a_before, h))
		np.testing.assert_array_equal(getattr(b, h), getattr(b_before, h))
