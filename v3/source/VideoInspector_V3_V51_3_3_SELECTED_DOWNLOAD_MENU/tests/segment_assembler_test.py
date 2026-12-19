from pathlib import Path
import pytest
from segment_assembler import assemble_ordered_segments


def test_ordered_segment_assembly_is_atomic_and_byte_checked(tmp_path):
    a = tmp_path / 'segment_00001.bin'
    b = tmp_path / 'segment_00002.bin'
    a.write_bytes(b'FIRST')
    b.write_bytes(b'SECOND')
    out = tmp_path / 'final.ts'
    result = assemble_ordered_segments([a, b], out, chunk_size=2)
    assert out.read_bytes() == b'FIRSTSECOND'
    assert result['input_count'] == 2
    assert result['bytes'] == 11
    assert not (tmp_path / 'final.ts.part').exists()


def test_assembly_refuses_missing_or_empty_segments(tmp_path):
    empty = tmp_path / 'empty.bin'
    empty.write_bytes(b'')
    with pytest.raises(RuntimeError, match='empty'):
        assemble_ordered_segments([empty], tmp_path / 'out.ts')
    with pytest.raises(RuntimeError, match='missing'):
        assemble_ordered_segments([tmp_path / 'missing.bin'], tmp_path / 'out.ts')
    assert not (tmp_path / 'out.ts').exists()


def test_assembly_cancellation_removes_partial_output(tmp_path):
    a = tmp_path / 'segment.bin'
    a.write_bytes(b'x' * 100)
    calls = {'n': 0}
    def cancel():
        calls['n'] += 1
        if calls['n'] > 1:
            raise RuntimeError('cancelled')
    with pytest.raises(RuntimeError, match='cancelled'):
        assemble_ordered_segments([a], tmp_path / 'out.ts', chunk_size=10, cancel_check=cancel)
    assert not (tmp_path / 'out.ts').exists()
    assert not (tmp_path / 'out.ts.part').exists()
