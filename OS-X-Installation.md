## Install Homebrew

[Homebrew](http://brew.sh/) is an open source software package manager.

```sh
$ ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```

## Install Prerequisite Packages

[pyenv](https://github.com/yyuu/pyenv) manages Python versions. [pyenv-virtualenv](https://github.com/yyuu/pyenv-virtualenv) adds [virtualenv](https://virtualenv.pypa.io/en/latest/) compatibility to pyenv.

[wxpython](http://wxpython.org/) is a Python wrapper for the [wxWidgets](http://wxwidgets.org/) toolkit.

```sh
$ brew install pyenv pyenv-virtualenv wxpython
```
_NOTE: At this point, David got [this error](https://gist.github.com/dlogan/4a2cc677401e49a75928) and had to agree to the Xcode license by launching Xcode and accepting it. You should NOT need to sudo here. David was then getting [this brew install error](https://gist.github.com/dlogan/af80af1261e3519dcd1e) and had to use [this solution](http://stackoverflow.com/questions/30781214/troubles-when-i-use-homebrew)_

```
sudo xcode-select --switch /Library/Developer/CommandLineTools
```

### Configure pyenv and pyenv-virtualenv

```sh
$ echo 'export PYENV_ROOT=/usr/local/var/pyenv' >> ~/.bash_profile
$ echo 'export PATH="$PYENV_ROOT/bin:$PATH"' >> ~/.bash_profile
$ echo 'eval "$(pyenv init -)"' >> ~/.bash_profile
```

```sh
$ echo 'eval "$(pyenv virtualenv-init -)"' >> ~/.bash_profile
```

```sh
$ source ~/.bash_profile
```

## Install Python

```sh
$ env PYTHON_CONFIGURE_OPTS="--enable-framework" pyenv install 2.7.10 
```

```sh
$ pyenv global 2.7.10
```

### Create a Virtual Environment

```sh
$ pyenv virtualenv 2.7.10 CellProfiler-2.7.10
```

```sh
$ pyenv activate CellProfiler-2.7.10
```

### Upgrade pip

[pip](https://pip.pypa.io/en/stable/) is an open source package manager for software written in Python.

```sh
$ pip install --upgrade pip
```

### Install Python Packages

```sh
$ pip install h5py libtiff matplotlib python-bioformats scipy zmq
```
_YMMV, but I got [this error](https://gist.github.com/dlogan/8653ac31ec475b2d1cec) when running the above command. It worked when I pip installed them individually._

```sh
$ pip install javabridge
```

### Install wxPython

```sh
$ ln -s /usr/local/Cellar/wxpython/3.0.2.0/lib/python2.7/site-packages/wx.pth /usr/local/var/pyenv/versions/CellProfiler-2.7.10/lib/python2.7/site-packages/wx.pth 
```

```sh
$ ln -s /usr/local/Cellar/wxpython/3.0.2.0/lib/python2.7/site-packages/wxversion.py /usr/local/var/pyenv/versions/CellProfiler-2.7.10/lib/python2.7/site-packages/wxversion.py
```

```sh
$ ln -s /usr/local/Cellar/wxpython/3.0.2.0/lib/python2.7/site-packages/wx-3.0-osx_cocoa/ /usr/local/var/pyenv/versions/CellProfiler-2.7.10/lib/python2.7/site-packages/wx-3.0-osx_cocoa
```

#### Fix wxPython Installation

```sh
$ pip install git+https://github.com/gldnspud/virtualenv-pythonw-osx.git
```

```sh
$ pyenv rehash
```

```sh
$ fix-osx-virtualenv `which python`/../..
```

## Install CellProfiler

```sh
$ git clone https://github.com/CellProfiler/CellProfiler.git ~/Documents/CellProfiler
```

```sh
$ cd ~/Documents/CellProfiler
```

```sh
$ python CellProfiler.py --build-and-exit
```

## Run CellProfiler

```sh
$ pythonw CellProfiler.py --do-not-build --do-not-fetch
```