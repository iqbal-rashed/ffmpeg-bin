import os
import urllib.request
import stat
from pathlib import Path
from .utils import get_binary_names, get_platform, get_architecture
from .constants import DOWNLOAD_BASE_URL

def get_bin_dir():
    """
    Returns the directory where binaries are stored.
    Defaults to a 'bin' directory inside the package.
    """
    pkg_dir = Path(__file__).parent.absolute()
    bin_dir = pkg_dir / "bin"
    bin_dir.mkdir(exist_ok=True)
    return bin_dir

def download_binaries(force=False):
    """
    Downloads ffmpeg and ffprobe binaries if they don't exist.
    """
    bin_dir = get_bin_dir()
    names = get_binary_names()
    
    binaries = {
        "ffmpeg": bin_dir / names["ffmpeg"],
        "ffprobe": bin_dir / names["ffprobe"]
    }

    for key, path in binaries.items():
        if not path.exists() or force:
            url = f"{DOWNLOAD_BASE_URL}/{names[key]}"
            print(f"Downloading {key} from {url}...")
            
            # Simple download using urllib
            with urllib.request.urlopen(url) as response, open(path, 'wb') as out_file:
                out_file.write(response.read())
            
            # Set executable permissions
            if os.name != 'nt':
                st = os.stat(path)
                os.chmod(path, st.st_mode | stat.S_IEXEC)
            
            print(f"Downloaded {key} to {path}")

    return binaries

def get_binary_path(name):
    """
    Returns the path to the requested binary, downloading if necessary.
    """
    bin_dir = get_bin_dir()
    names = get_binary_names()
    binary_name = names.get(name)
    if not binary_name:
        raise ValueError(f"Unknown binary: {name}")
    
    path = bin_dir / binary_name
    if not path.exists():
        download_binaries()
    
    return str(path)
