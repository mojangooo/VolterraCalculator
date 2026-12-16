import os
import sys
import types
from unittest.mock import MagicMock

import numpy as np
import pytest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(REPO_ROOT, 'src', 'volterra_calc')

for _sub in ('core', 'gpu', 'storage'):
	sys.path.insert(0, os.path.join(SRC_DIR, _sub))

os.environ.setdefault('MPLBACKEND', 'Agg')

# The core modules create an OpenCL GPU context at import time. These tests only
# cover the NumPy code paths, so OpenCL is replaced before any core module is imported.
sys.modules['pyopencl'] = MagicMock()
_opencl_util = types.ModuleType('opencl_util')
_opencl_util.create_context_and_queue = lambda *args, **kwargs: (MagicMock(), MagicMock())
sys.modules['opencl_util'] = _opencl_util

from Volterra_In_Out_7 import VolterraResponse  # noqa: E402


def make_system(seed=0, length=3, nlen=0):
	rng = np.random.default_rng(seed)
	system = VolterraResponse(use_opencl=False)
	system.set_kernels(
		float(rng.standard_normal()),
		rng.standard_normal(length),
		rng.standard_normal((length,) * 2),
		rng.standard_normal((length,) * 3),
		rng.standard_normal((length,) * 4),
		rng.standard_normal((length,) * 5),
		np.array([nlen] * 5),
	)
	return system


@pytest.fixture
def small_system():
	return make_system
