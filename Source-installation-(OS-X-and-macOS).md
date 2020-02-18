# Table of Contents
These are installations instructions for CellProfiler 3.1.9

1. [Installation](#installation)
1. [Usage](#usage)

## Installation

### Homebrew

Install [Homebrew](http://brew.sh):

```sh
$ ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```

#### Java

```sh
$ brew cask install java
```

#### MySQL

Install MySQL:

```sh
$ brew install mysql
```

#### Python

Install Python:

```sh
$ brew install python@2
```

#### wxPython

Install wxPython:

```sh
$ brew install bethac07/homebrew-core/wxpython
```

### pip

#### NumPy

```sh
$ pip2 install cython matplotlib numpy scipy
```

### CellProfiler

Install CellProfiler:

```sh
$ git clone https://github.com/CellProfiler/CellProfiler.git $HOME/CellProfiler
$ cd CellProfiler
$ git checkout v3.1.9

$ pip2 install --editable $HOME/CellProfiler
```
(Note, if you get the `NameError: name 'sys_platform' is not defined` error at this point, you can try 
```
$ pip2 uninstall distribute
$ pip2 install setuptools
```

## Usage

### Running CellProfiler

```sh
$ cellprofiler
```

### Running CellProfiler’s test suite:

```sh
$ cd $HOME/CellProfiler

$ python setup.py test
```

### Packaging CellProfiler:

```sh
$ cd $HOME/CellProfiler

$ python setup.py py2app
```