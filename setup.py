from setuptools import setup, find_packages

setup(
    name='EmotionDetection',
    version='1.0.0',
    packages=find_packages(),
    install_requires=[
        'flask',
        'requests'
    ],
    author='AI Studio',
    description='A Python + Watson NLP based emotion detection application.',
)
