from pathlib import Path

ROOT_DIR = Path(__file__).parent

COMPANY_DATA = ROOT_DIR/'company_data'
APP_DATA = ROOT_DIR/'app_data'

LONGFORM_RATIOS = APP_DATA/'longform_ratios.csv'
FILTERS = APP_DATA/'filters.csv'


MAX_DATA_AGE = 90
