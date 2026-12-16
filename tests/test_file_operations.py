import numpy as np
import pytest

import Volterra_File_Operations as file_ops


@pytest.mark.parametrize('nlen', [0, 1])
def test_write_then_read_returns_same_system(small_system, tmp_path, monkeypatch, nlen):
	monkeypatch.setattr(file_ops, 'KERNEL_DIR', str(tmp_path))
	original = small_system(seed=1, length=4, nlen=nlen)

	file_ops.writeKernels(original, name='T')
	loaded = file_ops.readKernels(name='T')

	assert loaded.h0 == pytest.approx(original.h0)
	for order in range(1, 6):
		np.testing.assert_allclose(getattr(loaded, f'h{order}'), getattr(original, f'h{order}'))
		assert getattr(loaded, f'len{order}') == getattr(original, f'len{order}')
		assert getattr(loaded, f'nLen{order}') == getattr(original, f'nLen{order}')


def test_write_creates_six_files(small_system, tmp_path, monkeypatch):
	monkeypatch.setattr(file_ops, 'KERNEL_DIR', str(tmp_path))

	file_ops.writeKernels(small_system(seed=1), name='T')

	assert sorted(p.name for p in tmp_path.iterdir()) == [f'h{n}T.csv' for n in range(6)]


@pytest.mark.xfail(
	strict=True,
	raises=IndexError,
	reason='Known bug: bundled CSVs in data/Volterra_Kernels use the old format with one header line '
		   '(length only); readKernels expects two (length and negative length).',
)
def test_bundled_measured_kernels_can_be_loaded():
	system = file_ops.readKernels(name='DUT', folderName='/lmh3401_corr')

	assert system.h1.shape == (80,)
	assert system.h2.shape == (20, 20)
