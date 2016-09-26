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

## Common problems

#### Errors on installing multiple packages simultaneously
Try installing them sequentially!
e.g.
```
sudo -H pip install --upgrade cython
sudo -H pip install --upgrade matplotlib
...
```



#### If you get 'brew' errors, this may help:
http://apple.stackexchange.com/questions/153790/how-to-fix-brew-after-osx-upgrade-to-yosemite

#### XCode issue
If you get this when running the "sudo -H pip install --upgrade ...":
```
xcode-select: error: tool 'xcodebuild' requires Xcode, but active developer directory '/Library/Developer/CommandLineTools' is a command line tools instance
```
Try solution here: http://stackoverflow.com/questions/17980759/xcode-select-active-developer-directory-error