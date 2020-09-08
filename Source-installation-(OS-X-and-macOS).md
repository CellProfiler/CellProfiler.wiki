The instructions below list the required steps for installing the upcoming version of CellProfiler, which will run on Python 3. These instructions were tested on MacOS Catalina (version 10.15).


## Setting up MacOS environment
Install [Homebrew](http://brew.sh):
```sh
$ ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```
#
Install [OpenJDK](https://openjdk.java.net/) with 
```sh 
$ brew cask install java
```
Set your `JAVA_HOME` environment variable by adding it to your `.zshrc` or `.bashrc` (depending on the Shell used). 
- For example, if your Java installation is located at `/Library/Java/JavaVirtualMachines/openjdk-14.0.2.jdk/Contents/Home` then add the following to your `.zshrc`: `export JAVA_HOME="/Library/Java/JavaVirtualMachines/openjdk-14.0.2.jdk/Contents/Home"`  
- Don't forget to source your .zshrc file
```sh
$ source ~/.zshrc
```
#
Install [Python 3](https://www.python.org/)
- Before installing python, you'll need to have GCC installed. This can be obtained by downloading XCode. Make sure you have an updated version of XCode, which can be downloaded from the Mac App Store. 
- If using a fresh installation of Xcode, you'll need to run `xcode-select --install` in your terminal:

```sh
$ brew install python
```
# 
Install [MySQL](https://www.mysql.com/):
```sh
$ brew install mysql
```
## Running CellProfiler from Source
Install CellProfiler in your directory of choice (here set to `$HOME/CellProfiler`):

```sh
$ git clone https://github.com/CellProfiler/CellProfiler.git $HOME/CellProfiler
$ cd CellProfiler 
$ pip3 install -e . 
```

Run CellProfiler by typing:
```sh
$ cellprofiler
```
