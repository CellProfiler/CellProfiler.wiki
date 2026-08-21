# Pixi Source Installation

There are many python package managers.
CellProfiler development is done using [Pixi](https://pixi.sh/latest/), because it is fast, it integrates with Conda Forge (i.e. `conda`, `mamba`, etc.) and PyPI (e.g. `pip`, `uv`, etc.), and it provides several conviniences.
It is always possible to install CellProfiler without using `pixi`. However, unless you are deeply tied to another package manager, we highly recommend using `pixi` as the de-facto way to install CellProfiler from source. If you would like to use a GUI to manage `pixi` environments, including CellProfiler, one is [available](https://prefix.dev/blog/introducing-pixi-gui).

[Installation of pixi](https://pixi.sh/latest/#installation) is easy, and comes in a single binary. If you have trouble, reference the [advanced section](https://pixi.sh/latest/advanced/installation/) of the Pixi docs.

## Initial Installations

There are currently some installations you will need to do prior to using Pixi to install CellProfiler from sourrce.
This is true regardless of using Pixi or any other package manager.
In fact using other package mangers would require even more installations.

### Mac

CellProfiler depends on packages which may need to be compiled for your machine.
This requires certain compilers to be present on your system, such as `clang` and `gcc`.
The Apple-developed [XCode](https://developer.apple.com/xcode/) tool will provide these for you, however it is a very large program.
Instead, Apple provides a small subset of XCode tools for use in the command line.

If you would like to have the full XCode IDE download it from the apple website.

For the command line tools, run:

```sh
xcode-select --install
```

Once complete, you may verify that the installation was successful by running:

```sh
xcode-select -p
```

If you see `/Library/Developer/CommandLineTools` in the output, it was successful.

If you did not have it already, the above installation also provides `git`, which is one method of downloading the CellProfiler source code.

### Windows

**Please Note** that the following installation instructions are for installing CellProfiler in the native Windows environment.
If using Windows Subsystem for Linux (WSL), activate WSL and follow the Linux instructions.

CellProfiler depends on packages which may need to be compiled for your machine.
This requires certain compilers to be present on your system for C/C++ source code.

In order to obtain these:

Download and install [Microsoft Visual C++ Redistributable 2015-2022](https://docs.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170)
Select the version appropriate for your architecture.
You can determine this by going to **Control Panel** then searching for **System** and looking next to "System type:" for your processor architecture. 

Download and install [Microsoft Visual Studio C++ build tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/) (click "Download Build Tools" button).
**NOTE**: Make sure to check "Desktop development with C++" under Desktop and Mobile in the installer.

If something goes wrong, [see here](https://wiki.python.org/moin/WindowsCompilers) for additional information.

The preferred way to download CellProfiler source code is using `git`.

Instructions for installing Git [are here](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git).
For those adverse to command lines, we recommend using [GitHub for Windows](http://windows.github.com/) (GFW) or [GitKraken](https://www.gitkraken.com/).

### Linux

#### Ubuntu
CellProfiler depends on packages which may need to be compiled for your machine.
This requires certain compilers to be present on your system for C/C++ source code.

To obtain these run:

```sh
sudo apt install -y build-essential
```

The preferred way to download CellProfiler source code is using `git`.
To install it:

```sh
sudo apt update && sudo apt install -y git
```

## CellProfiler 5

Please note that as of writing (May 23, 2025) CellProfiler 5 is under development and not yet released. This means its subject to change and breakage.

Download the CellProfiler source code, available on GitHub [here](https://github.com/CellProfiler/CellProfiler/).

If you have Git, then run:

```sh
git clone https://github.com/CellProfiler/CellProfiler.git
```

If you do not have Git, then click the "Code" button, then "Download ZIP", and extract the contents on your computer.

Navigate to the CellProfiler directory and install its dependencies:

```sh
pixi install -e dev
```


## CellProfiler 4

Please note that `pixi` was only added to CellProfiler in version 5, which is the development branch on GitHub.

There is a `pixi` file for CellProfiler version 4, however it is less maintained.
The [CellProfiler 4 dev repo](https://github.com/gnodar01/cp-42x-dev) is a consolidation of CellProfiler version 4 branches across various repos as submodules.

To download the source code, run:

```sh
git clone --recursive https://github.com/gnodar01/cp-42x-dev.git
cd cp-42x-dev
```

If building on Linux, the wx dependency is pinned to a particular Linux version (Ubuntu 24.04 as of August 2026); ensure you change the `pixi.toml` file to point to the wheel for your version of Linux. Linux wheels can be found at https://extras.wxpython.org/wxPython4/extras/linux/gtk3/

To install the dependencies, navigate to the root of the directory downloaded above, and run:

```sh
pixi install -e dev

```

## Running and Extending

To run CellProfiler:

```sh
pixi run -e dev cp
```

To install additional packages (e.g if you are using a CellProfiler plugin that requires extra packages), first find where your package is hosted.

If it is available on Conda Forge (i.e. if the package installation instructions specify `conda install <package_name>`), then run:

```sh
pixi add -e dev <package_name>
```

If there is another conda channel (i.e. not Conda Forge), you may add the conda channel using:

```sh
pixi workspace channel add <channel_name>
```

If it is not available on Conda Forge, or any other Conda channel, but is available on PyPI (i.e the package installation instructions specify `pip install <package_name>`), then run:

```sh
pixi add -e dev --pypi <package_name>
```

If the package is available as a pre-built binary (a wheel), this should work just fine. If it is not (only `sdist`), and is not pure python (has C/C++ extensions) it may require additional compile tools.
See the instructions available for the package you want to install.

