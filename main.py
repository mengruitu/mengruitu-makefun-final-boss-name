from pathlib import Path

output_dir = Path('/output')
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / 'entry.txt').write_text('The Ashen Sovereign', encoding='utf-8')
