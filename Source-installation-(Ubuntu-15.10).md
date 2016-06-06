This uses the latest CP version from GIT.

This procedure has been confirmed to work on a clean install of Ubuntu 15.10. First install system prerequisites for CellProfiler with apt. You will have to confirm the list of installed packages:

```
$ sudo apt-get update
$ sudo apt-get install \
    cython             \
    git                \
    libmysqlclient-dev \
    libhdf5-dev        \
    openjdk-8-jdk      \
    python-pip         \
    python-h5py        \
    python-matplotlib  \
    python-mysqldb     \
    python-scipy       \
    python-vigra       \
    python-wxgtk3.0    \
    python-zmq
```

Now checkout the CellProfiler sources where the install should reside. This example will check out to /opt:
```
$ sudo git clone https://github.com/CellProfiler/CellProfiler.git /opt/CellProfiler
$ cd /opt/CellProfiler/
```

Its possible to use a specific branch or tag of CellProfiler. The latest stable version is in branch 'stable', or specific versions can be found in tags. I.e. to use the latest stable, use:
```
$ git checkout stable
```
or to use version 2.2.0, use:
```
$ git checkout tags/2.2.0
```

Finally when you have checked out the version you want, start the compile and install of python dependencies with:
```
$ sudo python setup.py install
$ sudo pip install --editable .
```

You can then run CP, which has been installed in /opt/CellProfiler, as a normal user. The recommended way to do this is:
```
$ cd /opt/CellProfiler
$ python CellProfiler.py
```
