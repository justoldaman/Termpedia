from pathlib import Path

from kivy.app import App
from kivy.lang import Builder
from kivy.properties import DictProperty, StringProperty
from kivy.resources import resource_add_path
from kivy.uix.screenmanager import ScreenManager

from config_loader import main_config

BASE_DIR = Path(__file__).resolve().parent




