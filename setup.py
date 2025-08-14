from setuptools import setup, find_packages

setup(
    name="sorting_visualizer",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        'colorama==0.4.6',
        'termcolor==2.3.0',
        'numpy>=1.26.0',
    ],
    entry_points={
        'console_scripts': [
            'sorting-visualizer=src.main:main',
        ],
    },
)
