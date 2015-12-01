## Installation

Install [pip](http://pip.readthedocs.org/en/stable/), a package manager for software written in Python:

```sh
$ sudo -H python get-pip.py
```

Install [Homebrew](http://brew.sh), a package manager for OS X:

```sh
$ ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```

Use Homebrew to install a few of CellProfiler’s dependencies:

```sh
$ brew install matplotlib mysql numpy pillow scipy wxpython
```

Use pip to install or upgrade some of CellProfiler’s Python dependencies: 

```sh
$ sudo -H pip install --upgrade cython matplotlib numpy pillow pip pyobjc scipy wheel
```

Finally, use pip to install CellProfiler:

```sh
$ git clone https://github.com/CellProfiler/CellProfiler.git $HOME/CellProfiler

$ pip install --editable $HOME/CellProfiler --user
```

### Usage

#### Run CellProfiler

```sh
$ python -m CellProfiler
```

#### Run CellProfiler’s test suite

```sh
$ python setup.py test
```

#### Create a CellProfiler package (i.e. CellProfiler.app)

```sh
$ python setup.py py2app
```

### Common problems

#### CellProfiler crashes and returns:

```sh
ImportError: cannot import name _thread
```

Apple bundles an outdated version of [https://pypi.python.org/pypi/six](six). Fix the issue by removing the obsolete version:

```sh
$ sudo rm -fr /System/Library/Frameworks/Python.framework/Versions/2.7/Extras/lib/python/six.*
```
