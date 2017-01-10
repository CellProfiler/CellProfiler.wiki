This procedure has been confirmed to work on a clean install of Ubuntu 16.04. First install system prerequisites for CellProfiler with apt. You will have to confirm the list of installed packages:

```
$ sudo apt-get update
$ sudo apt-get upgrade
$ sudo apt-get install \
    cython             \
    git                \
    libmysqlclient-dev \
    libhdf5-dev        \
    libxml2-dev        \
    libxslt1-dev       \
    openjdk-8-jdk      \
    python-dev         \
    python-pip         \
    python-h5py        \
    python-matplotlib  \
    python-mysqldb     \
    python-scipy       \
    python-numpy       \
    python-vigra       \
    python-wxgtk3.0    \
    python-zmq
```

Checkout the CellProfiler sources:

```
$ git clone https://github.com/CellProfiler/CellProfiler.git
$ cd CellProfiler
```

Its possible to use a specific branch or tag of CellProfiler. The latest stable version is in branch 'stable', or specific versions can be found in tags. I.e. to use the latest stable, use:

```
$ git checkout stable
```

or to use version 2.2.0, use:

```
$ git checkout 2.2.0
```

Finally when you have checked out the version you want, you are ready to start the compile / install of python dependencies. 

```
$ sudo pip install --editable . --process-dependency-links
```

Alternatively, you can install CellProfiler into your home directory (preferred):

```
$ pip install --user --editable . --process-dependency-links
```

If you get an error `ImportError: No module named Cython.Build` run

```
pip install --upgrade cython
``` 

Finally,

```
$ cellprofiler
```

will run CellProfiler.

### Issues and Workarounds

There is an issue in 2.2.0 that breaks the java bindings in prokaryote. To work around the issue, its sufficient to re-install prokaryote from the CellProfiler source directory:
```
pip uninstall prokaryote
pip install prokaryote
```

### Uninstalling CellProfiler

```
pip uninstall cellprofiler
```
