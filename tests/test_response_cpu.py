import numpy as np

from Volterra_Operations_noncausal import wraparoundToOrdered


def test_cpu_h1_is_causal_convolution(small_system):
	system = small_system(seed=1, length=4)
	x = np.random.default_rng(7).standard_normal(20)

	y = system.H1(x)

	np.testing.assert_allclose(y, np.convolve(x, system.h1)[:len(x)])


def test_cpu_h1_impulse_response_equals_kernel(small_system):
	system = small_system(seed=1, length=4)
	impulse = np.zeros(10)
	impulse[0] = 1.0

	y = system.H1(impulse)

	np.testing.assert_allclose(y[:4], system.h1)
	np.testing.assert_allclose(y[4:], 0.0)


def test_wraparound_to_ordered_moves_negative_delays_to_front(small_system):
	system = small_system(seed=1, length=5, nlen=2)
	h1 = system.h1.copy()

	ordered = wraparoundToOrdered(system)

	np.testing.assert_allclose(ordered.h1, np.concatenate((h1[-2:], h1[:-2])))
	assert ordered.h2[0, 0] == system.h2[-2, -2]
	assert ordered.h2[2, 2] == system.h2[0, 0]
