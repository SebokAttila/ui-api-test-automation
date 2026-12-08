import yaml
from pathlib import Path
from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    @staticmethod
    def _load_selectors(yml_path: Path) -> dict:
        with open(yml_path, encoding="utf-8") as f:
            return yaml.safe_load(f)

    @staticmethod
    def _load_paths(yml_path: Path) -> dict:
        with open(yml_path, encoding="utf-8") as f:
            return yaml.safe_load(f)