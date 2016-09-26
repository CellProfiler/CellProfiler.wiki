# Table of Contents
1. [Installation](#installation)
1. [Usage](#usage)
1. [Common problems](#common_problems)



## Installation

Install [pip](http://pip.readthedocs.org/en/stable/), a package manager for software written in Python:

```sh
$ curl -O https://bootstrap.pypa.io/get-pip.py

$ sudo -H python get-pip.py
```

Install [Homebrew](http://brew.sh), a package manager for OS X:

```sh
$ ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```

Use Homebrew to install CellProfiler’s dependencies:

```sh
$ brew tap homebrew/python

$ brew install matplotlib mysql numpy pillow scipy wxpython
```

Use pip to install or upgrade CellProfiler’s Python dependencies: 

```sh
$ sudo -H pip install --upgrade cython matplotlib numpy pillow pip pyobjc scipy wheel
```

Finally, use pip to install CellProfiler:

```sh
$ git clone https://github.com/CellProfiler/CellProfiler.git $HOME/CellProfiler

$ pip install --editable $HOME/CellProfiler --user
```

If you already have it installed, and want to go a git pull, be sure to clean your directory after pulling
```
git clean -d -f -x
```

## Usage

### Run CellProfiler
_First, change to the directory in which CellProfiler resides, then:_
```sh
$ cellprofiler
```

### Check out an alternate branch
_First, choose the branch you want by looking for the branchname associated with a pull request, then:_
```sh
$ git checkout branchname
```

### Switch back to the master branch
```sh
$ git checkout master
```

### Check which branch you are using
```sh
$ git branch
```

### Run CellProfiler’s test suite

```sh
$ python setup.py test
```

### Create a CellProfiler package (i.e. CellProfiler.app)

```sh
$ python setup.py py2app
```

## Common_problems

### CellProfiler crashes and returns:

```sh
ImportError: cannot import name _thread
```

Apple bundles an outdated version of [six](https://pypi.python.org/pypi/six). Fix the issue by removing the obsolete version:

```sh
$ sudo rm -fr /System/Library/Frameworks/Python.framework/Versions/2.7/Extras/lib/python/six.*
```

#### Errors on installing multiple packages simultaneously
Try installing them sequentially!
e.g.
```
sudo -H pip install --upgrade cython
sudo -H pip install --upgrade matplotlib
...
```

#### Errors relating to an old version of Homebrew
If you have an old version of Homebrew installed already, you may need to uninstall it prior to this command:
```sh
$ ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```

Otherwise, when you run "brew tap homebrew/python" you may get an error like this: 
```sh
/usr/local/bin/brew: line 28: /usr/local/Library/brew.rb: Permission denied
```

#### If you get 'brew' errors, this may help:
http://apple.stackexchange.com/questions/153790/how-to-fix-brew-after-osx-upgrade-to-yosemite

#### XCode issue
If you get this when running the "sudo -H pip install --upgrade ...":
```
xcode-select: error: tool 'xcodebuild' requires Xcode, but active developer directory '/Library/Developer/CommandLineTools' is a command line tools instance
```
Try solution here: http://stackoverflow.com/questions/17980759/xcode-select-active-developer-directory-error

#### pyobjc error
If you get 
```
Command "python setup.py egg_info" failed with error code -9 in /private/tmp/pip-build-7EAnkB/pyobjc-framework-AddressBook
```
Upon running 
```
sudo -H pip install --upgrade pyobjc
``` 
then try installing pyobj-core first with 
```
sudo -H pip install --upgrade pyobjc-core
```
followed by 
```
sudo -H pip install --upgrade pyobjc
```
