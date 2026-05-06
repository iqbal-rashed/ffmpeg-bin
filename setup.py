import os
import sys
from setuptools import setup, find_packages
from setuptools.command.install import install
from setuptools.command.develop import develop

def download_binaries():
    try:
        # Import the downloader from the current directory
        sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
        from ffmpeg_local.downloader import download_binaries as dl
        dl()
    except Exception as e:
        print(f"Warning: Could not download binaries during install: {e}")
        print("They will be downloaded on first use instead.")

class PostInstallCommand(install):
    def run(self):
        install.run(self)
        download_binaries()

class PostDevelopCommand(develop):
    def run(self):
        develop.run(self)
        download_binaries()

setup(
    cmdclass={
        'install': PostInstallCommand,
        'develop': PostDevelopCommand,
    },
)
