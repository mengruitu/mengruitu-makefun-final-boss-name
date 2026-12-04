"""Write the make.fun Name the Final Boss entry.

The Ashen Sovereign evokes both a ruined realm and the ruler who presides
over it, giving the final encounter a setting and a foe in one name.
"""

from pathlib import Path

ENTRY_NAME = 'The Ashen Sovereign'


def main(output_dir: Path) -> None:
    name = ENTRY_NAME.rstrip()
    if not 1 <= len(name) <= 60:
        raise ValueError('The entry name must be 1 to 60 characters long.')

    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / 'entry.txt').write_text(name, encoding='utf-8')


if __name__ == '__main__':
    main(Path('/output'))
