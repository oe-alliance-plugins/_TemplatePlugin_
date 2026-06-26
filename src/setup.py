from setuptools import setup
import setup_translate

pkg = '__PLUGIN_TYPE__.__PLUGIN_NAME__'
setup(name='enigma2-plugin-__PLUGIN_TYPE_LOWER__-__PLUGIN_NAME_LOWER__',
       version='1.0',
       description='__PLUGIN_TYPE_LOWER__-__PLUGIN_NAME_LOWER__',
       package_dir={pkg: '__PLUGIN_NAME__'},
       packages=[pkg],
       package_data={pkg: ['*.png', '*.xml', 'locale/*/LC_MESSAGES/*.mo']},
       cmdclass=setup_translate.cmdclass,  # for translation
      )
