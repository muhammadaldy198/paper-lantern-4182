#!/usr/bin/env python3
"""
Make.fun Tiny Holiday Entry Generator
Bounty: Name a Tiny Holiday for Today

Final entry selected from 40 candidates through bracket elimination.
Criteria: charm + originality > memorable name > doable today > no filler
Winner: Ice Cube Opera (68 chars)
"""
import os


def main():
    """Write tiny holiday entry to entry.txt in output directory."""
    # Get output directory from environment or use default
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    
    # Final entry: sensory delight in everyday moment
    # Avoids template patterns, hits underused territory (sound-based holiday)
    # Specific detail (orange juice), whimsical verb (sing), universally doable
    entry_text = "Ice Cube Opera — Drop an ice cube in orange juice and listen to it sing\n"
    
    # Write entry
    output_path = os.path.join(output_dir, 'entry.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(entry_text)
    
    print(f"✓ Entry written to {output_path}")
    print(f"✓ Length: {len(entry_text.strip())} characters")


if __name__ == '__main__':
    main()
