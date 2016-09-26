# Table of Contents

1. [Installation](#installation)
1. [Usage](#usage)
1. [Common problems](#common_problems)

## Installation

### Homebrew

Install [Homebrew](http://brew.sh):

```sh
$ ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```

#### MySQL

Install MySQL:

```sh
$ brew install mysql
```

#### Python

Install Python:

```sh
$ brew install python
```

#### wxPython

Install wxPython:

```sh
$ brew install wxpython
```

### pip

#### NumPy

```sh
$ pip install numpy
```

### CellProfiler

Install CellProfiler:

```sh
$ git clone https://github.com/CellProfiler/CellProfiler.git $HOME/CellProfiler

$ pip install --editable $HOME/CellProfiler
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