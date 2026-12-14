#!/usr/bin/env python3
"""
Test suite for tiny holiday entry generator
Validates: UTF-8 encoding, 1-140 chars, single line, non-whitespace
"""
import os
import subprocess
import tempfile
import sys


def test_entry_generation():
    """Test that main.py generates valid entry.txt"""
    with tempfile.TemporaryDirectory() as tmpdir:
        # Run main.py with temp output directory
        env = os.environ.copy()
        env['MAKEFUN_OUTPUT_DIR'] = tmpdir
        
        result = subprocess.run(
            [sys.executable, 'main.py'],
            env=env,
            capture_output=True,
            text=True
        )
        
        # Check successful execution
        assert result.returncode == 0, f"main.py failed: {result.stderr}"
        
        # Read generated entry.txt
        entry_path = os.path.join(tmpdir, 'entry.txt')
        assert os.path.exists(entry_path), "entry.txt was not created"
        
        with open(entry_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove trailing newline for validation
        entry_line = content.rstrip('\n')
        
        # Validate: single line
        lines = content.splitlines()
        assert len(lines) == 1, f"Entry must be single line, found {len(lines)} lines"
        
        # Validate: 1-140 characters
        char_count = len(entry_line)
        assert 1 <= char_count <= 140, f"Entry must be 1-140 chars, got {char_count}"
        
        # Validate: not only whitespace
        assert entry_line.strip(), "Entry cannot be only whitespace"
        
        # Validate: UTF-8 encoding (implicit in successful read)
        assert isinstance(entry_line, str), "Entry must be valid UTF-8 text"
        
        print(f"✓ All tests passed")
        print(f"✓ Entry: {entry_line}")
        print(f"✓ Length: {char_count} characters")
        
        return True


def test_exact_content():
    """Test that entry matches expected final text"""
    with tempfile.TemporaryDirectory() as tmpdir:
        env = os.environ.copy()
        env['MAKEFUN_OUTPUT_DIR'] = tmpdir
        
        subprocess.run([sys.executable, 'main.py'], env=env, check=True)
        
        entry_path = os.path.join(tmpdir, 'entry.txt')
        with open(entry_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        expected = "Ice Cube Opera — Drop an ice cube in orange juice and listen to it sing\n"
        assert content == expected, f"Content mismatch:\nGot: {content!r}\nExpected: {expected!r}"
        
        print(f"✓ Content matches expected final entry")
        
        return True


if __name__ == '__main__':
    try:
        test_entry_generation()
        test_exact_content()
        print("\n✓ All tests passed successfully")
        sys.exit(0)
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)
