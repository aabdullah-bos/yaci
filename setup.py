from setuptools import find_packages
from setuptools import setup


with open("README.md", "r") as fh:
    long_description = fh.read()


setup(name='yaci',
      version='0.5.2',
      description='Yet Another Cache Implementation',
      author='Aquil H. Abdullah',
      author_email='aquil.abdullah@gmail.com',
      long_description=long_description,
      long_description_content_type="text/markdown",
      packages=find_packages(),
      python_requires='>=3.11',
      install_requires=[],
      extra_requires={
          'test': ['six', 'pytest', 'pytest-cov', 'tox', 'mock'],
          'all': ['six', 'jupyter', 'pytest', 'pytest-cov', 'tox', 'mock']
      },
      classifiers=['Programming Language :: Python :: 3',
                   'Programming Language :: Python :: 3 :: Only',
                   'Programming Language :: Python :: 3.11',
                   'Programming Language :: Python :: 3.12',
                   'Programming Language :: Python :: 3.13',
                   'Programming Language :: Python :: 3.14',
                   'Programming Language :: Python :: 3.15',
                  ],
      )
