from pathlib import Path
import os
ROOT_DIR = Path(__file__).parent.parent.parent.parent.parent
SRC_DIR = Path(__file__).parent.parent
INPUT_DIR = Path(os.path.join(SRC_DIR, 'Data', 'Input'))
OUTPUT_DIR = Path(os.path.join(SRC_DIR, 'Data', 'Output'))
INPUT_EXPERIMENT_DIR = Path(os.path.join(INPUT_DIR, 'Experiment'))
OUTPUT_EXPERIMENT_DIR = Path(os.path.join(OUTPUT_DIR, 'Experiment'))