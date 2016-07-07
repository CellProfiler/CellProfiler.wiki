There is currently a problem with **python-numpy** that prevents to compile CellProfiler on Ubuntu 16.04 LTS ([link to CellProfiler issue](https://github.com/CellProfiler/CellProfiler/issues/2113), [link to numpy issue](https://github.com/numpy/numpy/issues/7809)). However the issue is relatively easy to fix, by modifying one numpy source file. See below for instructions.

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

Finally when you have checked out the version you want, you are ready to start the compile / install of python dependencies. This will install python packages and a CellProfiler start script to sub-directories of /usr/local/. To avoid installing with sudo, the easiest solution is to temporarily allow write access to the required install directories using:
```
sudo chmod -R o+w \
    /usr/local/lib/python2.7/dist-packages \
    /usr/local/bin
```

NOTE: It is required to make a change to python-numpy, otherwise the compile will fail. This involves changing a system file, so do it at your own discretion. However the change has a relatively low probability to introduce problems. To perform the change, open /usr/lib/python2.7/dist-packages/numpy/distutils/misc_util.py in a text editor (i.e. vim):
```
sudo vim /usr/lib/python2.7/dist-packages/numpy/distutils/misc_util.py
```
Then change the function clean_up_temporary_directory() to add the test `if _tmpdirs is not None:` as outlined here:
```
_tmpdirs = []
def clean_up_temporary_directory():
    if _tmpdirs is not None:
        for d in _tmpdirs:
            try:
                shutil.rmtree(d)
            except OSError:
                pass
```

Then start the compile:
```
$ python setup.py install
$ pip install --editable .
```

Finally revoke the write permissions on the /usr/local sub-directories again:
```
sudo chmod -R o-w \
    /usr/local/lib/python2.7/dist-packages \
    /usr/local/bin
```

You can then run CP, which has been installed in /opt/CellProfiler, as a normal user. Since version 2.2.0, you can use the installed shell script `cellprofiler` from /usr/local/bin:
```
$ cellprofiler
```

Older versions used to start via python manually:
```
$ cd /opt/CellProfiler
$ python CellProfiler.py
```

### Issues and Workarounds

There is an issue in 2.2.0 that breaks the java bindings in prokaryote. To work around the issue, its sufficient to re-install prokaryote from the CellProfiler source directory:
```
pip uninstall prokaryote
pip install prokaryote
```

### Uninstalling CellProfiler and dependencies

To uninstall CellProfiler, delete the source directory at /opt/CellProfiler. Then delete the executable script from /usr/local/bin/cellprofiler. Optionally, you can also remove the python dependency packages at /usr/lib/python2.7/dist-packages, but *beware* that python dependency packages might be used by other python tools as well! The full instructions are:
```
rm -fr /opt/CellProfiler
rm -fr /usr/local/bin/cellprofiler
rm -fr /usr/lib/python2.7/dist-packages/*
```
