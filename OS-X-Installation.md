## Install Homebrew

Homebrew is an open source software package manager that simplifies the installation of software on OS X:

$ ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"

## Install pyenv

```
$ brew install pyenv
```

## Install Python 2.7.10

```
$ env PYTHON_CONFIGURE_OPTS="--enable-framework" pyenv install 2.7.10 
```

```
$ pyenv global 2.7.10
```

```
$ python --version
Python 2.7.10 
```

## Upgrade pip

```
$ pip install --upgrade pip
```

```
$ pip --version
pip 7.1.0 from /usr/local/var/pyenv/versions/2.7.10/Python.framework/Versions/2.7/lib/python2.7/site-packages (python 2.7)
```

```
$ git pull origin master
```

```
$ pyenv virtualenv 2.7.10 CellProfiler-2.7.10
```

```
$ pyenv virtualenvs
  CellProfiler-2.7.10 (created from /usr/local/var/pyenv/versions/2.7.10/Python.framework/Versions/2.7)
```

```
$ pyenv activate CellProfiler-2.7.10
```

```
$ brew install pyenv-which-ext
```

```
$ pip install h5py
```

```
$ pip install zmq
```

```
$ pip install matplotlib
```

```
$ pip install javabridge
```

```
$ pip install bioformats
```

Install wxPython 3.0

```
$ brew install wxpython
```

```
$ cd /usr/local/var/pyenv/versions/CellProfiler-2.7.10/lib/python2.7/site-packages/
```

```
$ ln -s /usr/local/Cellar/wxpython/3.0.2.0/lib/python2.7/site-packages/wx.pth wx.pth
```

```
$ ln -s /usr/local/Cellar/wxpython/3.0.2.0/lib/python2.7/site-packages/wx-3.0-osx_cocoa wx-3.0-osx_cocoa
```

Fix wxPython 3.0 Installation

```
$ pip install git+https://github.com/gldnspud/virtualenv-pythonw-osx.git
```

```
$ pyenv rehash
```

```
$ fix-osx-virtualenv `which python`/../..
```

```
$ pip install libtiff
```

```
$ pip install python-bioformats
```

```
$ python setup.py build install
```

```
$ python CellProfiler.py
```