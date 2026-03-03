from setuptools import setup, find_packages

setup(
    name="text-processor-tool",
    version="1.0.0",
    author="KARICHERLA DOONDI DURGA VIVEK",
    description="A command-line text processing tool",
    packages=find_packages(),
    install_requires=[],
    entry_points={
        'console_scripts': [
            'textprocessor=text_processor.cli:main',
        ],
    },
    python_requires='>=3.8',
)