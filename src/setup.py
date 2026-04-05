from setuptools import setup
import setup_translate

pkg = 'Extensions.ReconstructApSc'
setup(name='enigma2-plugin-extensions-reconstructapsc',
       version='3.0',
       description='Reconstruct missing or corrupt .ap and .sc files of movies',
       package_dir={pkg: 'ReconstructApSc'},
       packages=[pkg],
       package_data={pkg: ['images/*.png', '*.png', '*.xml', 'locale/*/LC_MESSAGES/*.mo', 'maintainer.info']},
       cmdclass=setup_translate.cmdclass,  # for translation
      )
