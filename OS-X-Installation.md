## Install Homebrew

Homebrew is an open source software package manager:

```sh
$ ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```

## Install Prerequisite Packages

```sh
$ brew install pyenv pyenv-virtualenv
```

## Install Python

```sh
$ env PYTHON_CONFIGURE_OPTS="--enable-framework" pyenv install 2.7.10 
```

```sh
$ pyenv global 2.7.10
```

### Upgrade pip

```sh
$ pip install --upgrade pip
```

### Create Virtual Environment

```sh
$ pyenv virtualenv 2.7.10 CellProfiler-2.7.10
```

```sh
$ pyenv activate CellProfiler-2.7.10
```

```sh
$ pip install h5py
```

```sh
$ pip install zmq
```

```sh
$ pip install matplotlib
```

```sh
$ pip install javabridge
```

```sh
$ pip install bioformats
```

Install wxPython 3.0

```sh
$ brew install wxpython
```

```sh
$ cd /usr/local/var/pyenv/versions/CellProfiler-2.7.10/lib/python2.7/site-packages/
```

```sh
$ ln -s /usr/local/Cellar/wxpython/3.0.2.0/lib/python2.7/site-packages/wx.pth wx.pth
```

```sh
$ ln -s /usr/local/Cellar/wxpython/3.0.2.0/lib/python2.7/site-packages/wx-3.0-osx_cocoa wx-3.0-osx_cocoa
```

Fix wxPython 3.0 Installation

```sh
$ pip install git+https://github.com/gldnspud/virtualenv-pythonw-osx.git
```

```sh
$ pyenv rehash
```

```sh
$ fix-osx-virtualenv `which python`/../..
```

```sh
$ pip install libtiff
```

```sh
$ pip install python-bioformats
```

```sh
$ python setup.py build install
```

```sh
$ python CellProfiler.py
```