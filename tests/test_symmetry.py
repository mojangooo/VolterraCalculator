from itertools import permutations

import numpy as np

from Volterra_Operations_noncausal import make_symmetrical, is_symmetrical


def test_make_symmetrical_result_is_symmetrical(small_system):
	system = make_symmetrical(small_system(seed=1))
	# Compared with a tolerance: averaging 120 permutations leaves ~1e-16 rounding
	# differences, which the exact comparison in is_symmetrical() reports as asymmetric.
	for order in range(1, 6):
		kernel = getattr(system, f'h{order}')
		for perm in permutations(range(order)):
			np.testing.assert_allclose(kernel, np.transpose(kernel, perm), rtol=0, atol=1e-12)


def test_make_symmetrical_is_idempotent(small_system):
	once = make_symmetrical(small_system(seed=1))
	twice = make_symmetrical(once)
	for order in range(1, 6):
		np.testing.assert_allclose(getattr(twice, f'h{order}'), getattr(once, f'h{order}'))


def test_make_symmetrical_keeps_h2_average_of_mirrored_entries(small_system):
	system = small_system(seed=1)
	h2 = system.h2.copy()
	result = make_symmetrical(system)
	np.testing.assert_allclose(result.h2, (h2 + h2.T) / 2)


def test_is_symmetrical_detects_asymmetric_h2(small_system):
	system = make_symmetrical(small_system(seed=1))
	system.h2[0, 1] = system.h2[1, 0] + 1.0
	assert not is_symmetrical(system)
