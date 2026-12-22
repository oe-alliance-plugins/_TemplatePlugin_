from re import search
from setuptools import setup
import setup_translate

pkg = '__PLUGIN_TYPE__.__PLUGIN_NAME__'
with open('__PLUGIN_NAME__/__init__.py', encoding='utf-8') as f:
    version = search(r'__version__ = "([^"]+)"', f.read()).group(1)  # The version is only kept there.

setup(name='enigma2-plugin-__PLUGIN_TYPE_LOWER__-__PLUGIN_NAME_LOWER__',
       version=version,
       description="__PLUGIN_DESCRIPTION__",
       package_dir={pkg: '__PLUGIN_NAME__'},
       packages=[pkg],
       package_data={pkg: ['*.png', '*.xml', 'locale/*/LC_MESSAGES/*.mo']},
       cmdclass=setup_translate.cmdclass,  # for translation
      )
